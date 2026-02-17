import os
from crewai import Agent, Task, Crew, Process
from langchain_community.tools import DuckDuckGoSearchRun

# ATENÇÃO: Na prática, não deixe sua chave exposta aqui se for subir para o GitHub público.
# O ideal é usar variáveis de ambiente na VM.
# os.environ["OPENAI_API_KEY"] = "SUA-CHAVE-AQUI"

# Ferramenta de busca (gratuita)
search_tool = DuckDuckGoSearchRun()

# Agente Pesquisador
pesquisador = Agent(
    role='Pesquisador Sênior',
    goal='Descobrir as últimas novidades sobre IA',
    backstory='Você é um especialista em tecnologia que adora investigar novas tendências.',
    tools=[search_tool],
    verbose=True,
    allow_delegation=False
)

# Tarefa
tarefa = Task(
    description='Pesquise na internet o que é "Agentic AI" e traga 3 pontos principais.',
    expected_output='Um resumo com 3 bullet points sobre o tema.',
    agent=pesquisador
)

# Equipe
crew = Crew(
    agents=[pesquisador],
    tasks=[tarefa],
    verbose=True
)

print("Iniciando a pesquisa...")
resultado = crew.kickoff()
print("######################")
print(resultado)