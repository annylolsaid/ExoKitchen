<img width="500" height="500" alt="exokitchen-removebg-preview (1)" src="https://github.com/user-attachments/assets/12b2c714-1e89-4dc3-a8c3-546d077753c7" />

INSTITUTO FEDERAL DE EDUCAÇÃO, CIÊNCIA E TECNOLOGIA DO RIO GRANDE DO NORTE
Campus Caicó – RN
DOCUMENTAÇÃO DO JOGO “EXO KITCHEN”
Componentes:
Anny Luyrara Medeiros Freire
Jayene Stefanny
Professor: Max Miller da Silveira
“Um pequeno passo para o homem, um grande passo para a exoculinária.”

1. Descrição Geral
Exo Kitchen é um jogo de culinária com elementos de RPG, ambientado no planeta Quarlob, habitado por uma população alienígena e liderado pelo ditador General Kaublorg.
A nação extraterrestre declarou a aniquilação total da raça humana. Para evitar que isso aconteça, os seres humanos precisam contribuir com algum tipo de serviço para os alienígenas. Nesse contexto, os astronautas Hoshigo Kaori e Carlo Araújo dos Santos foram designados para administrar uma barraca de comida alienígena, com o objetivo de salvar a humanidade da dizimação.

3. Objetivo do Jogo
O objetivo do jogo é fazer com que o jogador alimente o maior número possível de pessoas dentro do limite de cinco minutos. Para vencer, é necessário entregar os alimentos corretamente e garantir que os clientes tenham uma boa reação à comida recebida.
Ao final da fase, o jogador enfrenta o chefe final, Kaublorg, um cliente extremamente exigente. Para vencê-lo, será necessário demonstrar rapidez, precisão e capacidade de entregar a comida correta no momento certo.

4. Personagens Principais
Os personagens principais são Hoshigo e Carlo, dois astronautas que trabalham como cozinheiros e são responsáveis por preparar e entregar os alimentos.
Os personagens podem se movimentar apenas para a esquerda e para a direita. Seus movimentos precisam ser rápidos para atender ao maior número possível de clientes dentro do tempo limite.
Seus principais atributos são:
Velocidade: determina a rapidez com que os personagens se movimentam.
Pontuação: aumenta a cada cliente atendido corretamente.
Tempo: os personagens precisam agir antes que o tempo acabe.
Precisão: é essencial para entregar o pedido correto.

5. Inimigos e Obstáculos
Os inimigos do jogo são alienígenas com diferentes temperamentos, que influenciam diretamente seu comportamento.
Os tipos de comportamento incluem:
Alguns alienígenas são calmos e esperam por mais tempo.
Outros são impacientes e exigem rapidez no atendimento.
Alguns podem reagir negativamente caso recebam um pedido incorreto.
Além dos inimigos, o jogo apresenta obstáculos no cenário, como objetos que podem dificultar a movimentação dos personagens.
Ao colidir com inimigos ou obstáculos, o jogador pode:
Perder tempo.
Diminuir a pontuação.
Cometer erros nas entregas.

6. Sistema de Pontuação
Em Exo Kitchen, o jogador deve atender ao maior número possível de alienígenas durante um turno de cinco minutos.
A pontuação varia de acordo com a reação dos clientes à comida recebida:
Incrível: o cliente amou a comida (+20 pontos).
Bom: o cliente gostou da comida (+15 pontos).
Mediano: o cliente não gostou nem desgostou da comida (+5 pontos).
Ruim: o cliente não gostou da comida (-10 pontos).
Péssimo: o cliente detestou a comida (0 pontos).

5.1. Bônus de Pontuação
O jogador pode ganhar pontos adicionais nas seguintes situações:
Entrega rápida (+5 pontos): entregar o prato em menos de 30 segundos.
Pedido perfeito (+5 pontos): entregar o pedido completamente correto.
Entrega rápida e pedido perfeito (+10 pontos): entregar o pedido corretamente em menos de 30 segundos.

5.2. Penalidades na Pontuação
A pontuação também pode ser reduzida nas seguintes situações:
Entrega lenta (-5 pontos): o jogador demora mais de 30 segundos para preparar o prato e, dependendo da paciência do alienígena, pode perder o pedido.
Pedido errado (-5 pontos): o jogador entrega o pedido ao cliente errado ou prepara o pedido incorretamente.
Pedido errado e entrega lenta (-10 pontos): o jogador demora para entregar o pedido e também o entrega incorretamente.

7. Sistema de Vidas
O jogador possui três chances de errar um pedido ou perder um cliente. Caso essas três chances sejam esgotadas, o jogador perde a partida.

8. Controles
Serão utilizadas as teclas WASD, as setas do teclado e o mouse, quando necessário.
Durante a parte de culinária, poderão ser utilizados Quick Time Events (QTEs), nos quais o jogo solicitará que o jogador pressione uma tecla em um determinado momento.

9. Fluxo do Jogo
O jogo começa no apartamento de Hoshigo, onde o jogador poderá explorar o ambiente caso deseje. Em seguida, o jogador segue para o restaurante.
Durante a partida, os alienígenas aparecem solicitando determinados pratos. O objetivo é manter a qualidade da comida e atender ao maior número possível de clientes durante o intervalo de cinco minutos.
Caso o jogador tenha um, dois ou nenhum pedido errado, ele vence. Entretanto, se a quantidade de pedidos errados chegar a três, o jogador perde.

10. Regras do Jogo
Nas áreas que não são a lanchonete, o jogador pode se movimentar apenas para a esquerda e para a direita.
Ao entrar em contato com uma parede, ocorre uma colisão.
O mapa é limitado aos ambientes explorados do jogo.

11. Estrutura do Projeto
O jogo possui uma pasta principal dividida em subpastas, conforme a estrutura apresentada abaixo:
exo_kitchen/
│
├── assets/
│   ├── sprites/
│   ├── sounds/
│   └── music/
│
├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── main.py
│   ├── game_state.py
│   │
│   └── entidades/
│       ├── __init__.py
│       ├── player.py
│       ├── inimigo.py
│       └── spritesheet.py
│
├── requirements.txt
└── README.md


10.1. Divisão de Responsabilidades
Anny Luyrara Medeiros Freire: trilha sonora, código e assets.
Jayene Stefanny Souza da silva: trilha sonora, código e assets.

11. Funcionalidades Mínimas
Na primeira versão de Exo Kitchen, deverá funcionar a parte da gameplay focada na culinária, com HUDs e controles ajustados.

12. Melhorias Futuras
As melhorias previstas para o jogo incluem:
Expansão do mapa.
Expansão da história do jogo.
Dublagem.
Cutscenes animadas.

13. Alterações Realizadas no Projeto
Durante o desenvolvimento, diversos cenários e funcionalidades foram removidos ou modificados devido às dificuldades encontradas na implementação.
Entre as mudanças realizadas estão a remoção do TUNI (Tradutor Universal), a retirada dos cenários do quarto de Hoshigo e do caminho até a lanchonete, além da simplificação do sistema de cardápio, tornando o jogo mais simples.
O objetivo inicial do jogo não foi alterado e permanece o mesmo.

14. Estado Atual do Desenvolvimento
Até o momento, já foram implementadas diversas funcionalidades, incluindo as sprites de Hoshigo e a mecânica principal do jogo, que já está pronta.
Entretanto, ainda há funcionalidades que precisam ser implementadas ou aprimoradas, como as sprites restantes, a organização dos níveis de dificuldade e o sistema de pontuação.
Atualmente, estima-se que aproximadamente 60% do jogo esteja concluído. A equipe continuará trabalhando nas melhorias e na implementação das funcionalidades restantes.
Também está sendo considerada a adição de músicas para tornar o jogo mais divertido.

