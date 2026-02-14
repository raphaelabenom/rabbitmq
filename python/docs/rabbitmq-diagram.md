# Interação RabbitMQ entre Serviços

Este diagrama ilustra a interação básica entre serviços usando RabbitMQ, explicando os conceitos fundamentais.

```mermaid
sequenceDiagram
    participant Produtor as Serviço Produtor
    participant Exchange as Exchange (RabbitMQ)
    participant Queue as Queue
    participant Consumidor as Serviço Consumidor
    Produtor->>Exchange: Publica mensagem
    Exchange->>Queue: Roteia mensagem (baseado em binding)
    Consumidor->>Queue: Consome mensagem
    Note over Produtor, Consumidor: Conceitos principais: Produtor envia mensagens para Exchange, Exchange roteia para Queue(s) via bindings, Consumidor recebe mensagens da Queue
```

## Explicação dos Conceitos

- **Produtor (Publisher)**: Serviço que envia mensagens para o RabbitMQ.
- **Exchange**: Componente do RabbitMQ que recebe mensagens dos produtores e as roteia para filas com base em regras (bindings). Tipos comuns: Direct, Topic, Headers, Fanout.
- **Queue**: Fila onde as mensagens são armazenadas até serem consumidas.
- **Consumidor (Consumer)**: Serviço que recebe e processa mensagens da fila.
- **Binding**: Regra que conecta um exchange a uma fila, definindo como as mensagens são roteadas.

Este fluxo permite comunicação assíncrona e desacoplada entre serviços.

Entenda o que é um message broker e como ele permite comunicação assíncrona e resiliente entre serviços. Compare com HTTP, destacando o uso de um intermediário (broker) e a não necessidade de esperar por respostas, ideal para sistemas distribuídos.