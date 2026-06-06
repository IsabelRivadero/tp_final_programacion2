# --- VARIABLES ---
# Variables dinámicas para capturar las máquinas actuales de tu app
MACHINE_IDS := $(shell fly machine list --json | grep -o '"id": "[^"]*' | cut -d'"' -f4)

# --- CONFIGURACIÓN ---
# Sumamos 'run-local' a la lista de comandos virtuales (.PHONY)
.PHONY: help status list destroy-all deploy-clean logs run-local

# --- COMANDOS ---

# Comando por defecto si ponés solo "make" en la terminal
help:
	@echo "Comandos para el TP Final:"
	@echo "  make run-local    - Corre la API localmente en tu computadora para hacer pruebas rápidas"
	@echo "  make deploy-clean - Borra las máquinas colgadas y fuerza un deploy sin caché"
	@echo "  make logs         - Muestra los logs en tiempo real para ver errores de Python"
	@echo "  make status       - Revisa el estado actual en Fly.io"

status:
	fly status

list:
	fly machine list

destroy-all:
	@if [ -z "$(MACHINE_IDS)" ]; then \
		echo "⚠️ No hay máquinas activas para destruir."; \
	else \
		for id in $(MACHINE_IDS); do \
			echo "💥 Destruyendo máquina: $$id..."; \
			fly machine destroy $$id --force; \
		done; \
	fi

deploy-clean:
	@make destroy-all
	@echo "🚀 Lanzando deploy forzando la lectura de Dockerfile..."
	fly deploy --no-cache

logs:
	fly logs

# Corre la API localmente en tu computadora para hacer pruebas rápidas
run-local:
	uvicorn main:app --host 127.0.0.1 --port 8000 --reload