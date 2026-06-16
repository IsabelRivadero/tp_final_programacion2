# --- VARIABLES ---
# Se utiliza el operador '=' para que la evaluación sea diferida.
# Esto evita llamadas a la API de Fly.io al ejecutar la aplicación de forma local.
MACHINE_IDS = $(shell fly machine list --json | grep -o '"id": "[^"]*' | cut -d'"' -f4)

# --- CONFIGURACIÓN ---
.PHONY: help status list destroy-all deploy-clean logs run-local

# --- COMANDOS ---

help:
	@echo "Comandos para el TP Final:"
	@echo "  make run-local    - Corre la API localmente para hacer pruebas rápidas"
	@echo "  make deploy-clean - Borra las máquinas colgadas y fuerza un deploy sin cache"
	@echo "  make logs         - Muestra los logs en tiempo real para ver errores de Python"
	@echo "  make status       - Revisa el estado actual en Fly.io"

status:
	fly status

list:
	fly machine list

destroy-all:
	@if [ -z "$(MACHINE_IDS)" ]; then \
		echo "No hay maquinas activas para destruir."; \
	else \
		for id in $(MACHINE_IDS); do \
			echo "Destruyendo maquina: $$id..."; \
			fly machine destroy $$id --force; \
		done \
	fi

deploy-clean:
	@make destroy-all
	@echo "Lanzando deploy forzando la lectura de Dockerfile..."
	fly deploy --no-cache

logs:
	fly logs

run-local:
	uvicorn main:app --host 127.0.0.1 --port 8000 --reload