# Oficina de localização de Pax Autocratica

O projeto tem uma só edição, a de Steam para Windows com o mod de idioma independente. O [guia público](../README.md) explica a instalação. Esta oficina é para a Ella e para a manutenção técnica. Não há tradutor automático.

## Primeira sessão da Ella

Após o clone ou pull habitual, entre na raiz do repositório. No Ubuntu Server 24.04 LTS ARM64, faça **um único preflight**, antes de qualquer tradução.

```sh
python3 -B translation-work/toolkit.py doctor
```

Se o resultado não for `passed`, pare e envie a saída completa ao mantenedor. Não atualize hashes para contornar uma falha. O comando exige Linux aarch64/arm64, Python 3.10+ e a biblioteca padrão. Ele verifica os recibos, lê uma amostra binária, exercita reconstrução e CSV Unicode em memória e confere a base vigente. Não precisa de Steam, UnityPy, Mono, sudo ou rede. Um Python ausente gera erro do shell. `MISSING_RUNTIME` identifica versão insuficiente, `MISSING_DEPENDENCY` indica arquivo obrigatório ausente, `CHECKSUM_MISMATCH` indica divergência de bytes, `UNSUPPORTED_ARCHITECTURE` identifica plataforma e `MALFORMED_TEST_DATA` aponta falha de leitura/reconstrução.

**Windows AMD64** foi verificado com Python 3.14.8, inclusive `doctor --local`. **Ubuntu ARM64** é o destino esperado e permanece sem teste real até o preflight da Ella. A opção `--local` serve ao desenvolvimento e não substitui esse teste.

1. Leia o [briefing do jogo](docs/briefing-do-jogo.md) e este guia. Consulte o glossário e as decisões de estilo se já existirem. Crie e mantenha `translation-work/docs/glossario.md` e `docs/estilo.md` conforme decidir termos e vozes. Registre dúvidas com as chaves.
2. Execute `status` e `resume`. Veja `reports/sync-latest.md`, o JSON correspondente e o manifesto em `translations/manifest.json`. A primeira extração usa lotes de 500, com um último menor.
3. Trabalhe em grupos manejáveis. Abra o lote indicado por `next_batch` e procure `next` pelo ID. Confira falante, destinatário e referente das falas, chaves relacionadas e observações. Traduza somente `PTBR`. Para manter um nome em inglês intencionalmente, escreva o valor aprovado no campo.
4. Aplique, confira e faça checkpoints de progresso no Git sem tocar na saída. Só após revisar todas as pendências faça o build explícito. Combine com Yuri qualquer teste dentro do jogo.

## Comandos a partir da raiz

Substitua `python3` por `python` no Windows. As respostas são JSON. `--json` inclui as mudanças individuais nas simulações. Falhas devolvem código diferente de zero.

```sh
python3 -B translation-work/toolkit.py status
python3 -B translation-work/toolkit.py resume
python3 -B translation-work/toolkit.py apply --payload /tmp/revisao.json
python3 -B translation-work/toolkit.py check
python3 -B translation-work/toolkit.py diff
```

O payload UTF-8 é um objeto com `generation` do manifesto, `expected_count` inteiro e `updates`. Modelo esquemático, com valores que devem ser substituídos pelos do registro e pela redação revisada:

```json
{
  "generation": "<generation>",
  "expected_count": 1,
  "updates": [
    {"id": "<id>", "source_fingerprint": "<source_fingerprint>", "PTBR": "<texto aprovado>"}
  ]
}
```

`apply` aceita somente os três campos indicados por atualização. Repetir o mesmo valor é seguro. `--replace` substitui texto já aprovado após revisão. `--partial` salva as linhas válidas e indica rejeitadas com código 1. Corrija e reenvie só as pendentes. IDs duplicados, desconhecidos ou geração errada invalidam a operação toda. `check` aceita progresso parcial. Não altere os dados de origem nem traduza o identificador. `PTBR=""` significa pendência.

## Origem, identidade e limites

A versão `0.198.0.211329` usa Unity 6000.0.37f1, IL2CPP e I2 Localization. O importador abre `Pax Autocratica_Data/data.unity3d` em leitura, identifica o único `I2Languages` em `resources.assets` (path ID inicial 2232) e preserva o trecho binário de nome, registros e idiomas em `EN/Pax Autocratica_Data/data.unity3d/resources.assets/I2Languages.assets`. O caminho após `data.unity3d` representa a hierarquia interna. A cópia não inclui o cabeçalho de referências nem a configuração remota no fim do objeto. Não é um pacote Unity instalável. A reconstrução binária exata é testada nesse trecho, sem redistribuir todo o jogo.

O manifesto fixa SHA-256, versão, origem, inventário e catálogo independente da cópia em EN. Os 45.541 termos iniciais incluem 374 exclusões registradas em `profile.excluded`, como fontes, ícones, links isolados, chave de ativação e posições vazias. Das 45.167 entradas, 44.712 têm inglês utilizável, 454 recorrem ao chinês e uma usa francês. `Galaxy/` também tem alemão e uma observação em chinês. A barra final faz parte da chave e sua utilização em jogo precisa de confirmação. `EN` permanece literal. Se estiver vazio ou contiver só espaços, leia `original_languages[source_language]`. `Remarks` pode esclarecer contexto. Os cinco idiomas originais permanecem disponíveis como dados de consulta.

O identificador é `I2Languages#` seguido da chave exata. `row` é a ordem nativa, nunca a identidade. As famílias e os exemplos de contexto estão no briefing. Há textos legados e não há prova de que cada chave apareça no jogo atual. A carta, recursos gráficos e falas fora de I2 não integram o CSV. A triagem do catálogo não comprova cobertura de cenas inacessíveis.

O validador conserva a multiplicidade das variáveis, a sequência de tags, escapes, links e quebras, inclusive marcação irregular já presente na fonte. Permite reordenar parâmetros entre chaves. Não corrige markup automaticamente. Revise à mão espaços de junção, concordância, rótulos entre colchetes, números, atalhos, trechos técnicos e tamanho visual.

## Atualizações e recuperação de contexto

Apenas a leitura da instalação requer UnityPy 1.25.4, usado no Windows. No ambiente de manutenção use `python -m pip install UnityPy==1.25.4` em um ambiente virtual se necessário. Para uma primeira extração em repositório sem lotes use `extract --game-root "G:\SteamLibrary\steamapps\common\Pax Autocratica"`. O comando recusa sobrescrever progresso. `--batch-size` aceita 1 a 500 na criação.

```powershell
python -B translation-work/toolkit.py update-sources --dry-run
python -B translation-work/toolkit.py update-sources
python -B translation-work/toolkit.py update-sources --game-root "G:\SteamLibrary\steamapps\common\Pax Autocratica" --dry-run --json
```

A descoberta considera o último caminho local, bibliotecas padrão e `libraryfolders.vdf`. Confere app.info, versão, o objeto e, quando disponível, AppID 1067360 e build da Steam. Diante de ambiguidade use a raiz com o executável no `--game-root` e repita sem `--dry-run` após a análise. O caminho local fica ignorado. Não altere arquivos da instalação.

`sync` compara EN com o catálogo aceito, mesmo após uma substituição manual em EN. `sync --source-root /originais/EN` espera a mesma hierarquia. `sync --source-file /originais/I2Languages.assets` aceita o trecho de tabela definido acima, cuja procedência externa precisa ser conferida. Use `diff --source-file ... --json` ou `sync --dry-run --json` para prever mudanças. `diff` sem argumento mostra o último relatório e compara seu hash com a fonte atual. Se uma tentativa falhar, a mensagem no terminal prevalece e o relatório anterior continua sendo o da última sincronização aceita.

Correspondências exatas retêm tradução e lote. Movimentos atualizam a posição. Mudanças de texto, idiomas auxiliares ou observações invalidam só a unidade afetada. Renomear equivale a remover e adicionar. A revisão antiga fica em `history/`. Os relatórios mostram IDs, lotes, contagens, classificações e valores anteriores e atuais nas atualizações. Para a carga inicial os valores estão no catálogo. Commitar EN, manifesto, lotes, histórico e relatórios juntos preserva a comparação no próximo clone. Um novo formato, outro objeto de idioma ou uma mudança de esquema requer revisão técnica.

## Saída instalável e publicação

```sh
python3 -B translation-work/toolkit.py check
python3 -B translation-work/toolkit.py build
python3 -B translation-work/toolkit.py verify-output
python3 -B translation-work/toolkit.py package
```

Somente `build` gera `PTBR/`. É bloqueado se houver pendências. O mod usa `PTBR/Mods/Pax-PTBR/manifest.json` e `PTBR/Mods/Pax-PTBR/Languages/Localization.csv`. O carregador local requer a subpasta `Languages`. Preservamos o registro de idioma testado no menu, com cabeçalho `Key,Português (Brasil)[pt-BR>en-US]`, UTF-8 sem BOM e linhas CRLF. O limite por CSV é 16 MiB. A leitura de volta confere ordem, valores e estrutura. A instalação muda de caminho porque o jogo recebe mods em `Mods` e mantém a tabela original empacotada. Não copie EN para o jogo.

O manifesto `translation-work/build-manifest.json` acompanha a árvore completa no mesmo commit. `verify-output` verifica inventário e hashes sem montar novamente o mod. `package` cria um ZIP local opcional e ignorado. Após um push autorizado em `main` com mudanças em `PTBR/**`, [release.yml](../.github/workflows/release.yml) valida o SHA, empacota só o conteúdo de PTBR e publica apenas `PTBR.zip` em [Releases](https://github.com/isyuricunha/pax-autocratica-traducao-portugues-brasileiro/releases). Primeira versão `v1.0.0`, depois incremento de patch por conteúdo diferente. O changelog compara os registros da tag publicada com o commit atual. Progresso nos JSONL não publica. Em falha de rede, reexecute sobre o mesmo commit. Rascunhos conflitantes ou tags divergentes exigem inspeção. `docs-status` consulta o GitHub em leitura. A automação foi ensaiada com Git temporário e API simulada, sem publicação real.

## Integridade, espaço e falhas

`.gitattributes` fixa LF para texto da oficina e preserva os bytes de EN, PTBR e amostras. `engine-shapes.json`, scripts, configuração e amostra entram em `toolchain.json`, cujo hash fica em `runtime-support.json`. Revise mudanças do adaptador antes de atualizar recibos. Não ignore uma divergência. A suíte usa `python -B -m unittest discover -s translation-work/tests -v`.

`.state/` é local e ignorado. Há uma trava por operação, staging de arquivos alterados, verificação de edições concorrentes, cópia dos bytes anteriores, substituição atômica por arquivo e diário de recuperação. Não leia nem publique uma árvore durante uma operação. Se houver interrupção, execute `status`, depois `recover`. Use `recover --break-lock` só após confirmar o encerramento do processo. Preserve edições externas conflitantes antes de reconciliar. `rollback` desfaz a última transação verificada se o conteúdo ainda corresponder. O Git mantém a história durável.

`config.json` limita cópias concluídas a 10 e 512 MiB no total, com reserva de 16 MiB para staging. O comando `gc --dry-run` lista cópias elegíveis. `gc` aplica a política sem remover a última recuperação nem operações pendentes. O erro de orçamento informa a necessidade de espaço. Ajuste os limites somente após revisão e atualize os recibos de integridade com a manutenção técnica. Não apague o diário à mão.

## Direitos

Leia [LICENSE](../LICENSE), [a permissão adicional](../GAME-DEVELOPER-PERMISSION.md) e [CONTRIBUTING](../CONTRIBUTING.md). A licença pública CC BY-NC-SA 4.0 e a permissão gratuita para integração oficial comercial com créditos alcançam somente material autorizado. Exija consentimento explícito antes de integrar contribuições originais. O catálogo contém textos de terceiros. Verifique as condições do jogo e os direitos de redistribuição antes de tornar as fontes públicas. A preparação local e o teste do mod não conferem esses direitos.
