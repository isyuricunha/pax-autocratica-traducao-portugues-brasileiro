# Pax Autocratica • caderno de contexto para a Ella

Base de pesquisa: edição Steam, Acesso Antecipado, `0.198.0.211329`, build `27478190`. Há **spoilers** de diálogos, eventos e decisões. As palavras em inglês são referências da fonte. As escolhas finais de terminologia e estilo ficam para o glossário.

## O que o jogador faz

A [página da Multiverse na Steam](https://store.steampowered.com/app/1067360/) identifica o estúdio como desenvolvedor e editor e situa a entrada em Acesso Antecipado em 10 de agosto de 2026. A seção *About This Game* explica a combinação incomum de administração de colônia, sátira política e combate roguelite em primeira pessoa. A [central da Steam](https://steamcommunity.com/app/1067360/allnews/) permite confrontar os sistemas com novidades de cada atualização. Este perfil parte da tabela local, não presume que toda função antiga ainda esteja acessível.

O jogador governa e combate. Na colônia, moradia, condições de trabalho, vigilância, propaganda e punição alteram o que os habitantes pensam e fazem. Uma política pode render devoção, medo ou revolta. Em expedições pelo sistema Tyris, a tropa busca recursos, negocia, recruta, enfrenta navios e participa de combates com infantaria, blindados e mechas. Um oponente enfraquecido pode voltar à base como prisioneiro e passar por doutrinação. A mudança de posição social importa para os termos usados em cada tela. Compare *citizen*, *soldier*, *prisoner*, *enemy* e *deserter* antes de aproximá-los.

O mesmo acontecimento chega por canais diferentes. A interface resume o efeito mecânico, o Estado justifica sua decisão, um soldado conta o que sofreu e um colega reage. Em `Story/ExpText_Player_Pers2_Rage_Race1_Support0_01` o relato registra a reprimenda do líder. Na variante `Support2_01` há desprezo por sua autoridade. Em `Support2_Fear_01` a memória da bronca provoca medo. Preservar essa diferença dá ao jogador uma pista do estado emocional da população.

## Mapa das referências

| Núcleo | Evidência na tabela | Questão para a revisão |
|---|---|---|
| Tyris, Auroria e a fronteira | `Setup/MainMenu_NewGame`, `HUD/DialogueTitle_913017`, `HUD/DialogueTitle_910114` | O primeiro identifica o sistema. Os outros apontam uma base de fronteira e uma reserva de relíquias. Um nome de lugar não identifica a facção de quem está falando. |
| Urslan e o combate | `HUD/StarWar_Tutorial_Progress10` e `11`, `Event/VO_S3_Wild_01` e `02` | Há marcação de alvo, transmissão de coordenadas e disparo de *Auroria's Eye*. Diferenciar o ataque, a arma e o alvo *Urslan Aberrant*. Os *Energy Beacons* são referências visuais no campo. |
| A máquina pública | `Event/TotalitarianEvent_Content_8210701`, `Event/OfficeBook_2` e `3` | A requisição no distrito exterior de *Fortress Zero* e os decretos sobre comida e papel tratam assuntos banais com solenidade. O contraste carrega a piada. Conservar numeração e diagramação. |
| Disciplina militar | `Story/MissionDialogue_22170_01` até `04`, inclusive `OP1` | A inspeção começa com vários desertores, passa a uma pessoa sob custódia e pede uma decisão. A resposta oferecida ao jogador muda o ponto de vista. |
| Religião e relato | `Story/BaseDiag_2021103_6`, `Event/TotalitarianEvent_OP1_70051` | A crença sobre a *Sacred Tree* é atribuída a terceiros. A pergunta que aproxima *Supreme Codex* e *Holy Book* não basta para declarar os nomes intercambiáveis. |
| Tecnologias e equipamento | `Setup/Tutorial_Description_19_0`, `Galaxy/GalaxyItem_Desc_1115535`, `Galaxy/GalaxyItem_Information_4350035` | Há tecla dinâmica de movimento, amplificação de dano recebido e benefício de alimento. Conferir direção e duração do efeito antes de escolher o verbo. |

### Elysia, Vaphina e Coven — relato de personagens

Leia juntas as nove falas `Story/NPCChat_Zone1_12949_01` a `_09`. A história começa no antigo império de Elysia, onde a origem de Vaphina e a posição militar de Coven complicam a relação. Após a destruição do império por Urslan, ele propõe partir. Ela recusa diante da crise de sucessão. Ele reúne soldados e passa a atacar na região. A voz que conta os fatos especula sobre vingança e uma possível aliança com os *Scourgeborn*. O motivo e o desfecho alternativo são opiniões. Não há data absoluta nessa sequência.

A primeira fala traz *Koven* e as seguintes usam *Coven*. `Story/BaseDiag_1003206_5` também usa *Coven* e liga o nome ao comando dos *Scourgeborn*. A ligação da antiga família real à chefia da *Federation* reaparece nas variantes `_1`, `_3` e `_4`. Registrar a divergência de grafia para revisão. A coexistência de termos antigos como *Galaxy*, *NFT* e referências a *Earth From Another Sun* na base compartilhada exige cautela. Estar no catálogo não prova que uma missão pertença à campanha atual.

## Quem fala, quem ouve e de quem se fala

Este quadro é uma referência versionada por chave nativa. O JSONL registra `key`, `row`, `source_language` e `original_languages`, inclusive `Remarks` quando existe. Confronte os registros vizinhos e variantes antes de decidir concordância. A ordem da tabela ajuda a achar o contexto, mas pode divergir da ordem de execução.

| Referência | Falante e destinatário | Referente e grau de certeza |
|---|---|---|
| `NPCChat_Zone1_12949_01…09` | Narrador sem identificação confirmada, interlocutor convocado a opinar em `_07` | Vaphina é tratada por *she/her* em `_02`, `_04` e `_06`. Coven recebe *he/him* em `_03` e `_09`. Evidência textual forte para os referentes. |
| `MissionDialogue_22170_01…04` | Relator se dirige a *Leader*. A opção `OP1` é uma resposta possível do jogador. | *He* em `_04` retoma o desertor específico. Não caracteriza todas as pessoas que desertam nem a identidade do líder. |
| `Story/BaseDiag_1003008_5` | Provocação informal, interlocutor tratado diretamente | *Her* personifica o império. Seria erro atribuir esse pronome à pessoa que fala. |
| `NPC/NPC_Name_800000…800002` | Rótulos de pessoa, sem vínculo provado com cada fala | O primeiro identifica *You*. Os outros expressam irmãs mais velha e mais nova. O parentesco é explícito, a identidade da pessoa que lê não. |
| `HUD/CityNpcGender_0…2` | Rótulos de interface | Existem opções sem informação, masculina e feminina. Não há mapeamento seguro delas para todos os eventos. |
| `Story/ExpText_Status_Pers1_Injured2_Race1_Support1_01` e `Pers3_Injured2_Race1_01` | Uma pessoa registra a própria lesão ou um relato menciona `{0}` | Identidade dinâmica. Na variante `Race6` há descrições de dano a uma unidade. Evitar deduzir gênero ou espécie de um sufixo numérico. |

Não foram encontradas famílias `Speaker_*` ou `ScriptJessica` nesse inventário. `VO` sugere uma fala de voz, não identifica o intérprete nem o gênero. `Pers2` pode trazer “me” e o líder em terceira pessoa. `Race6` usa vocabulário de registro de dados e `BaseDiag_1003206_4` invoca um fluxo de pensamento coletivo. São pistas de voz e não uma tabela comprovada de espécies. A família `HUD/NarrativeTrait_*` inclui atitudes como *Conformist* e *Skeptic*. Evitar encaixar cada atitude em um código de `Support` sem prova de execução.

## Decisões de linguagem e revisão ao jogar

- **Registro.** Compare a formalidade de `OfficeBook` com os insultos de `HUD/RandomInteractDialogue_1_1_6` e `_12`. Em `BaseDiag_1003206` há contrações, sintaxe deliberadamente fragmentada e versões analíticas do mesmo fato. Diferenciar as vozes sem inventar sotaques regionais.
- **Frases montadas.** `Story/ExpText_Player_StatusStay_Suffix` começa com espaço e continua uma frase. `Story/ExpText_System_Reaction_Suffix_1…3` alterna grupo, amigos e uma pessoa parceira. Confira número, pontuação, espaço inicial e se `{0}` recebe estado, nome ou sentimento. Em `HUD/Building_Function_Button_33_4204771` o possessivo liga um nome a uma nave. Evitar exigir gênero de um valor desconhecido.
- **Interface.** `Galaxy/GalaxyItem_Name_*`, `Information_*` e `Desc_*` podem compartilhar o número. Consultar as três famílias. Distinguir receita, projeto, peça e efeito. Em combate, recarga de arma, recuperação de escudo, perfuração de armadura e dano em ponto fraco têm efeitos diferentes. Não trocar aumento por redução, dano recebido por causado ou porcentagem por pontos.
- **Sintaxe.** `{0:P,N}` ocupa posição de nome ou vocativo, `{0:K,7,1}` aparece em instrução de tecla e `{0:I,4108013}` contém um identificador. Não editar o interior. Preservar tags, links, percentuais e quebras. `[Blueprint]` e `[Recipe]` aparecem como rótulos visíveis, ao contrário de variáveis entre chaves. Não foi comprovado um seletor gramatical universal de plural ou gênero.
- **Teste do menu.** O mod registrou o idioma e exibiu acentos. `Setup/MainMenu_Options` sozinho não alterou *Settings*. Conferir `HUD/MENU_SETTINGS`, `HUD/Setting_Menu` e outras ocorrências homônimas. A carta de Freeman e Yoko não foi encontrada em texto nessa tabela. Sua origem gráfica permanece incerta.

## Fontes e limites

A referência primária de cada chave é a [tabela nativa preservada](../../EN/Pax%20Autocratica_Data/data.unity3d/resources.assets/I2Languages.assets) e o [catálogo de registros](../translations/manifest.json). Consulte também [a ficha oficial](https://store.steampowered.com/app/1067360/) para os sistemas anunciados. O enredo acima deriva das falas, inclusive quando elas divergem. O teste visual cobriu o menu e não demonstrou alcance de todas as missões, seletores de personagens ou limites de cada caixa de texto. Registrar no glossário as decisões aprovadas, a chave de origem e as dúvidas a verificar na próxima sessão.
