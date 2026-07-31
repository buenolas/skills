# Grafo de dependências e waves

Para cada ticket, identificar contratos consumidos, estruturas prévias, dependentes, arquivos compartilhados e o tipo da dependência: técnica, funcional ou operacional. Registrar somente dependências reais em `blockedBy`; não inferi-las por ordem ou numeração.

Antes de planejar waves, detectar ciclos. Para cada ciclo, nomear os tickets envolvidos, explicar a causa, reorganizar a divisão e extrair um contrato mínimo apenas se houver uso imediato e concreto. Não criar uma fundação genérica para romper o ciclo.

Uma wave contém somente tickets que podem seguir em paralelo sem depender de PR não mergeado nem gerar conflito alto em arquivos centrais, banco ou contratos. A Wave 1 contém apenas tickets sem blockers. Após merge, liberar individualmente cada ticket cujos blockers específicos estejam todos satisfeitos; não esperar toda a wave se isso não for necessário.

Ao apresentar o plano, incluir uma tabela com ticket, `blockedBy`, wave, motivo e potenciais conflitos. Explicar por que tickets paralelos não conflitam ou movê-los para waves distintas.

