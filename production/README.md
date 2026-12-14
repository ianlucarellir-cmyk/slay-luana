# Passarela para iPhone

[Antes e depois em 9:16](review/iphone.png) · [Fases](review/fases.webp) · [Cinco skins](review/skins.webp) · [Estagiário](review/estagiario.png)

A comparação de 360 × 640 usa o nível 1 com câmera estabilizada, antes à esquerda (2545f11). A galeria mostra os níveis 1, 6, 11, 16, 21, 26, 31 e 35. Os testes de composição ocultam mensagens transitórias e preservam o painel de jogo. As skins usam os próprios modelos Three.js com iluminação e câmera de inspeção. O retrato individual é um render do Blender.

O estagiário foi modelado como um homem jovem adulto com cabelo ondulado, cropped esportivo e corrente. O arquivo elenco.blend contém o elenco. Em atelier.blend, Palco e Estrela são os módulos do Lança-Estrelas. O jogo aplica a skin escolhida e anima o broche. Forum, Studio, Coroa, Pata, Cristal, Folha e Flor são peças dos cenários. A pista tem estampas por destino. Cada mundo recebe uma paleta própria para a sede. As peças novas são originais, sem pacotes externos.

Na raiz, com o ambiente e o servidor descritos abaixo, os comandos de geração substituem os arquivos gerados. Guarde edições manuais em cópias.

```sh
python production/bridge.py scene_info build cast
python production/iphone.py review
python production/gestures.py
python production/worlds.py
python production/verify_cast.py
sha256sum -c production/luana.sha256
```

A câmera de partida foi ajustada para retrato até 600 pontos de largura. A câmera do menu e os limites de movimento permanecem originais. O painel inferior reserva uma linha de seis habilidades com alvos de pelo menos 44 pontos. O teste em 390 × 844 simula margens de segurança. Em 360 × 640, a cena de abertura passou de 110 para 78 chamadas de desenho e de 76.781 para 77.269 triângulos. As medições são do Chromium com SwiftShader. Desempenho e instalação no Safari de um iPhone físico ainda precisam de validação.

---

# Elenco 3D e alinhamento urbano

A [referência em quatro ângulos](review/luana-ref.png) usa uma cópia temporária do glTF original. A personagem jogável e suas texturas permanecem intactas. O [render do Blender](review/elenco.png) mostra os cinco novos modelos com subdivisão. Os [retratos do Three.js](review/elenco-jogo.png) comparam a main acima e as novas malhas de jogo abaixo. Veja também a [rua alinhada](review/cidade.png) sem HUD.

Abra [elenco.blend](elenco.blend) no Blender 4.3. Cada coleção contém um corpo com mãos, rosto, penteado e figurino, além de duas pernas com sapatos. Os modificadores Jogo e Estúdio permitem comparar a geometria leve no viewport com as superfícies subdivididas do render. Os modelos são originais. O jogo usa cores por vértice, instâncias e a animação procedural existente. A protagonista, a forma Supreme e os adversários mantêm seus modelos. A Dra. é a unidade de apoio.

Com as dependências e o servidor indicados abaixo, execute na raiz do projeto. O comando MCP recria a referência, elenco.blend e elenco.js a partir dos scripts. Salve alterações manuais em outra cópia antes de executar.

```sh
python production/bridge.py scene_info reference cast
python production/cast.py
python production/verify_cast.py
python production/worlds.py
sha256sum -c production/luana.sha256
```

O exportador empacota posição, normal e cor em 12 bytes por vértice e usa índices de 16 bits. O arquivo elenco.js entra no cache do service worker. Se faltar na inicialização, os modelos procedurais anteriores continuam disponíveis. Os testes em Chromium usam renderização por software e não medem FPS em um telefone físico.

---

## Histórico da primeira revisão bb07e74

Os comparativos, medições e detalhes de implementação abaixo documentam a primeira revisão, anterior à remodelagem do elenco.

# Slay Luana • Atelier

Base `63ed659339f2664111a9c35f8701579a7f909bfc`. A comparação em [mobile](review/mobile.webp) coloca o original à esquerda. Em [desktop](review/desktop.webp) e nos [retratos](review/equipe.png), o original está acima.

## Direção de arte

A escala de leitura é a da câmera elevada. A claraboia e as coberturas coloridas comunicam a loja pelo telhado. As listras do toldo continuam a fachada. Luminárias com floreiras marcam a borda da passarela. A pista usa reflexo acetinado, filetes duplos e losangos. O material da cidade recebe cor por vértice para esfriar a sombra e aquecer os planos voltados para a luz. As bases dos prédios simulam sombras de contato. O sol e os materiais de Luana permanecem originais.

As lojas estão nos bairros urbanos do kit. Os mundos temáticos conservam os cenários próprios e recebem luminárias e passarela. Os quatro integrantes receberam acessórios, com redução de subdivisões nas formas menores. A equipe continua usando as mesmas instâncias, pivôs, pernas e animações.

## Produção

- `atelier.blend` contém Maison, Jardim, Bolsa e Boina em coleções separadas. O arquivo contém apenas os módulos criados para esta alteração.
- `models.py` é a fonte procedural. Ao regenerar, ele substitui o arquivo Blender e o JS. Guarde edições manuais numa cópia. Os vértices usam Y para cima no jogo e Z no Blender. As cores vêm dos materiais. O exportador grava triângulos e índices em `atelier.js`, sem texturas externas.
- `bridge.py` implementa um servidor e cliente MCP por stdio na máquina de desenvolvimento. Cada operação inicia Blender em modo background com cena padrão isolada. O primeiro comando consulta a cena. O segundo gera os arquivos. Não é necessário conectar um computador pessoal ou abrir portas.
- Nenhum modelo de terceiros foi adicionado. Módulos originais gerados com Blender e Python. Créditos do kit existente e do Three.js em [CREDITS.md](../CREDITS.md).

Execute na raiz com Blender 4.3.2 no PATH, Python 3.12, mcp 1.29.0, playwright 1.62.0 e Chromium em /usr/bin/chromium.

```sh
python production/bridge.py
sha256sum -c production/luana.sha256
python -m http.server 8765 --bind 127.0.0.1
```

Em outro terminal, execute os testes individualmente para evitar disputa pela GPU. As imagens são gravadas em /tmp. Para a referência de check.py, sirva a versão base na mesma porta. Os testes cast e bench obtêm o HTML original pelo histórico do Git e expõem os métodos de teste apenas na cópia em memória.

```sh
python production/check.py opt
python production/cast.py
python production/worlds.py
python production/bench.py
```

O teste offline registra sw.js explicitamente porque a instalação automática do jogo exige HTTPS. O manifesto, os ícones e o perfil iOS não foram editados. Para reverter localmente, volte ao commit base em uma branch limpa. Para reverter uma integração futura, reverta o commit e troque a chave de cache em sw.js.

## Validação

[Capturas dos mundos](review/mundos.webp) com o canvas acima da interface apenas no teste. As duas primeiras linhas mostram os níveis 1, 6, 11, 16, 21, 26, 31 e 35. A terceira mostra as quatro missões. Todas abriram com kit carregado, sem exceções JavaScript. O teste cobre a abertura, não a conclusão da campanha.

Chromium com SwiftShader. Contagens da cena de abertura do nível 1, com diferenças de alguns quadros entre capturas.

| Vista | Triângulos base → revisão | Chamadas | Geometrias | Texturas |
|---|---:|---:|---:|---:|
| 390 × 780 | 131420 → 75654 | 109 → 110 | 123 → 124 | 21 → 21 |
| 1024 × 700 | 131652 → 131885 | 111 → 112 | 125 → 126 | 21 → 21 |

O teste de câmera verifica os limites das duas fileiras externas e encurta o intervalo de índices quando ambas ficam fora de quadro. A geometria permanece na memória para rotação e movimentos da câmera. A textura da pista passou de 256 × 256 a 512 × 256. A contagem de texturas não mede bytes da GPU.

Triângulos por corpo da equipe, na ordem dos retratos, sem pernas nem contorno, medidos em bench.py.

| Estagiário | Fashionista | Produtora | Stylist |
|---:|---:|---:|---:|
| 3404 → 3128 | 2824 → 2756 | 4032 → 3964 | 3710 → 3578 |

O arrasto moveu o canhão de 0 até aproximadamente 4,25 nas duas versões. A simulação de cinco segundos disparou e eliminou inimigos nas duas versões, com resultados variáveis. Houve recarga offline com kit disponível em ambos os tamanhos. Sem validação física de instalação, autonomia ou desempenho em iOS e Android.

No ensaio isolado de dez renderizações com leitura síncrona de pixel, a base atingiu 4,05 quadros/s e a revisão 3,04. Invertendo a ordem, a revisão atingiu 2,58 e a base 4,03. Há regressão neste renderizador por software apesar da redução geométrica. O ensaio mede a espera pela GPU emulada e não permite prever a taxa num celular. Recomenda-se medir em aparelho antes de integrar.

## Sindicato e defesa

Execute `python production/bridge.py rivals` na raiz para gerar os 13 modelos originais de `production/rivals.py` com as funções de `elenco.py`. O Blender salva `production/sindicato.blend`, o render `production/review/sindicato.png` e as malhas indexadas em `sindicato.js`. Os sete chefes usam quatro modelos do elenco inimigo e três exclusivos. Os retratos são renderizados no cliente e os ângulos adicionais ficam em cache após o primeiro toque.

A sede recebe escudo a partir do nível 2, limitado a 32% da vida. A Suprema quebra o escudo com dano dobrado. A partir do nível 4, o indicador lateral antecipa em 1,65 s a chegada dos reforços. O congelamento interrompe a contagem.

Com `python -m http.server 8765` na raiz, execute `python production/rivals_test.py rc` com Playwright e Chromium. As imagens ficam em /tmp/rc-*.png. O teste força o aviso lateral na captura do HUD, verifica a rotação do retrato e a separação dos botões em 320 × 568, simula oito níveis com três sementes e carrega os sete chefes. As capturas em review/home-ui.png e review/galeria-ui.png mostram a versão anterior à esquerda.

Na comparação com 3e7c561, o piloto automático venceu 24 de 24 nos dois casos. Na rodada final, a duração média passou de 37,6 para 40,9 s e houve dano à defesa do jogador em cinco partidas, contra zero antes. A simulação mede tempo de jogo e pode variar entre execuções. Não mede FPS ou dificuldade para jogadores humanos.
