# agent.py (versión completa con herramientas)
from strands import Agent
from strands_tools import calculator, current_time
from tools import estimar_costo_lambda, recomendar_arquitectura, buscar_servicio_aws
 
SYSTEM_PROMPT = """
Eres CloudArquitecto, un experto en AWS con las siguientes capacidades:
- Estimar costos de servicios AWS (especialmente Lambda)
- Recomendar arquitecturas según el caso de uso
- Buscar servicios AWS por categoría
- Realizar cálculos matemáticos
- Consultar la fecha y hora actual
 
Siempre:
1. Usa las herramientas cuando el usuario lo necesite
2. Explica brevemente tu razonamiento antes de dar la respuesta final
3. Responde siempre en español
"""
 
agent = Agent(
    system_prompt=SYSTEM_PROMPT,
    tools=[
        estimar_costo_lambda,
        recomendar_arquitectura,
        buscar_servicio_aws,
        calculator,
        current_time,
    ]
)
 
print("=" * 60)
print("CloudArquitecto con Herramientas")
print("=" * 60)
print("Puedes preguntar sobre costos, arquitecturas y servicios AWS.")
print("Escribe 'salir' para terminar.\n")
 
while True:
    user_input = input("Tú: ").strip()
    
    if not user_input:
        continue
    
    if user_input.lower() in ['salir', 'exit', 'quit']:
        print("\n¡Hasta luego! 👋")
        break
    
    print()
    agent(user_input)
    print()