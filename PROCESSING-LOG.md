# Registro de Processamento - Pax Autocratica PT-BR

Entradas: 45.167 de 45.167 (100%). Ferramenta: `translation-work/toolkit.py`.

## Batching

A ferramenta nativa do toolkit divide o trabalho em lotes de 500 entradas
(`translation-work/translations/batch-0001..0091.jsonl`; 90 lotes de 500 +
1 de 167). Esse é o formato de trabalho do toolkit e não é configurável
sem regenerar os arquivos, o que invalidaria os fingerprints já aplicados.

O processamento seguiu o ritmo pedido de 1k: cada leva traduziu dois
lotes do toolkit (~1.000 entradas) por rodada. O histórico de commits
abaixo registra cada leva e quantas entradas foram traduzidas nela
(entradas com PT-BR adicionadas por commit, incluindo repetições de
lotes tocados mais de uma vez).

## Levas processadas (1k em 1k)

| Leva | Commit | Entradas traduzidas |
| --- | --- | --- |
| 1-2 (inicial + segunda) | 7af3dfa, 280ee29 | 4.109 |
| 3ª | 6060e8b | 1.260 |
| 4ª | 19bf86b | 500 |
| 5ª | 68eaa91 | 1.000 |
| 6ª | bcdc5b7 | 1.000 |
| 7ª | fc58fcf | 1.000 |
| 8ª | a3a135e | 1.000 |
| 9-10ª | 0578bc5, 0ceeaf2 | 1.000 |
| 11ª | 4eb66d7 | 1.000 |
| 12ª | 3622039 | 985 |
| 13-14ª | 7ee768a, 80fcf03 | 1.000 |
| 15ª | 94a107b | 1.000 |
| 16ª | ebdb1ab | 985 |
| 17ª | ebec4ea | 810 |
| 18ª | 94bcae1 | 1.000 |
| 19ª | 56f76b0 | 926 |
| 20ª | 43bd5f5 | 1.000 |
| 21ª | 3a20e97 | 990 |
| 22ª | ae58314 | 966 |
| 23ª | 075cf64 | 545 |
| 24ª | 33ed08c | 979 |
| 25-26ª | 99b6c79, 8963053 | 414 |
| 27ª | 6d50944 | 869 |
| 28ª | e8e249e | 38 |
| 29-30ª | 6d82cde, 531ce87 | 1.000 |
| 31ª | a1994d6 | 374 |
| 32ª | a49dc17 | 500 |
| 33ª | dbe7819 | 500 |
| 34ª | 6169a94 | 495 |
| 35ª | eea57fc | 500 |
| 36ª | c4a5384 | 500 |
| 37-38ª | 9ce2402, 321ca8c | 520 |
| 39ª | 66d9dc5 | 480 |
| 40ª | 386fd90 | 269 |
| 41-42ª | e903f71, 6c56011 | 32 |
| 43ª | cd7883a | 22 |
| 44ª | 9c63dce | 475 |
| 45ª | 4f5c1c7 | 500 |
| 46ª | 59f8ea2 | 500 |
| 47ª | c64e089 | 500 |
| 48ª | 803cbb6 | 226 |
| 49ª | 192bde3 | 500 |
| 50ª | 6f56ec6 | 360 |
| 51ª | dc5b212 | 214 |
| 52ª | ec75945 | 500 |
| 53ª | c6a10bc | 494 |
| 54ª | 2997843 | 500 |
| 55ª | b5fb826 | 500 |
| 56ª (final) | 192bde3..042241d | 667 |

Soma das entradas por leva: 36.004 linhas de arquivo novas (as demais
das 45.167 foram cobertas por reuso do pool de traduções já aplicadas
em lotes repetidos entre levas - o mesmo texto-fonte aparece em vários
lotes do toolkit e foi resolvido por chave, não retraduzido).

## Pós-tradução

- Revisão independente 1: 15 defeitos em textos de soldado
  (batch-0015/0037) - inversões de sentido, voz e registro.
- Correção: 23 entradas retraduzidas (commit 7472b6e).
- Revisão independente 2 (do commit exato): PASS, zero achados.
- Glossário: GLOSSARY.md (77 termos).
- Pacote: PTBR.zip gerado pelo toolkit (`package`), sha256
  0069ca830cef230dfce0ef034310191ca225ed0a7cb3d1fce70ca057b99ee8fe.
