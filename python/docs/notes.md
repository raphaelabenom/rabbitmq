Tecnologias similares:
- Apache kafka
- Amazon SQS
- ActiveMQ


Protocolo AMQP

Publisher
Produtor publicador
Responsavel por enviar mensagens. Script ou aplicação que gera mensagens e as envia para o RabbitMQ.

Exchange
Componente do RabbitMQ que recebe mensagens dos produtores e as roteia para filas com base em regras (bindings). Tipos comuns: Direct, Topic, Headers, Fanout.

Fila (Queue)
Fila onde as mensagens são armazenadas até serem consumidas. Pode ser configurada para garantir durabilidade, persistência e outras características.

Consumer
Consumidor que recebe e processa mensagens da fila. Pode ser um script ou aplicação que se inscreve para receber mensagens de uma fila específica e executa ações com base nessas mensagens.

--
Type Direct: Roteia mensagens para filas com base em uma chave de roteamento exata.

Type Fanout: Roteia mensagens para todas as filas vinculadas, independentemente de chaves de roteamento ou cabeçalhos.

Type Topic: Roteia mensagens para filas com base em padrões de chave de roteamento, permitindo correspondências parciais.

Type Headers: Roteia mensagens com base em cabeçalhos personalizados, permitindo regras de roteamento mais flexíveis.

x-local-random: Uma extensão do RabbitMQ que permite a geração de chaves de roteamento aleatórias para mensagens, facilitando testes e simulações de carga.

Exemplo de uso:
1. O produtor publica uma mensagem com a chave de roteamento "order.created" para uma exchange do tipo Topic.
2. A exchange roteia a mensagem para todas as filas vinculadas que
tenham um padrão de chave de roteamento que corresponda a "order.created" (por exemplo, "order.*" ou "order.created").
3. Os consumidores inscritos nessas filas recebem a mensagem e processam as informações sobre a criação do pedido.

