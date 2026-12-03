# Sistema de Loadout de Naves

Aplicação de linha de comando para montar e administrar loadouts de naves
espaciais. O usuário escolhe fabricante, tamanho, componentes e armas; o
sistema valida as regras de compatibilidade e energia e salva as naves em
arquivos locais.

## Funcionalidades

- Criar loadouts de naves com fabricante, componentes e armas.
- Consultar os loadouts salvos.
- Atualizar os dados de um loadout.
- Consultar os catálogos de componentes e armas.
- Validar tamanho, compatibilidade dos itens, componentes obrigatórios,
  quantidade de armas e consumo de energia.
- Calcular os bônus do fabricante para escudo, cooler, armas e produção de
  energia.
- Disparar armas; armas balísticas consomem munição e podem ser recarregadas.
- Persistir catálogos e loadouts na pasta `data`.

## Arquitetura, POO e padrões

### Organização das classes e fluxo

- `main.py`: menu e interação com o usuário.
- `model/nave.py`: classe `Nave`, que reúne os itens escolhidos e valida
  tamanho, energia, quantidade de armas e presença dos componentes obrigatórios.
- `model/componentes.py`: classe-base `Componente` e componentes especializados
  (`PowerPlant`, `Cooler`, `Shield`, `Radar` e `MotorDeDobra`). Cada tipo
  mantém seus atributos específicos, como produção de energia, resfriamento,
  bloqueio, alcance ou velocidade de dobra.
- `model/armas.py`: classe-base `Arma` e armas especializadas
  (`ArmaEnergia`, `ArmaBalistica` e `ArmaInterdicao`). A arma balística mantém
  munição atual e máxima; os outros tipos não precisam de recarga.
- `model/enums.py`: enumerações para fabricantes, tipos e classes, além dos
  bônus associados a cada fabricante.
- `model/persistencia_txt.py`: conversão entre os objetos do domínio e os
  registros JSON armazenados nos arquivos `.txt`; também oferece operações
  para carregar, salvar e atualizar os dados.

O fluxo principal é: o menu lê as escolhas, cria os objetos do domínio, a
classe `Nave` valida a montagem e `PersistenciaTxt` grava os dados. Ao consultar
um loadout, a persistência lê os registros e reconstrói os objetos
correspondentes.

### Pilares da POO

Os pilares da Programação Orientada a Objetos aparecem da seguinte forma:

- **Abstração:** `Nave`, `Componente` e `Arma` representam conceitos do
  domínio; `Componente` e `Arma` concentram características comuns.
- **Encapsulamento:** os atributos dos objetos são mantidos privados e
  disponibilizados por propriedades e métodos.
- **Herança:** tipos específicos de componentes e armas herdam suas
  características das respectivas classes-base.
- **Polimorfismo:** as classes especializadas implementam comportamentos
  próprios, como `exibir_dados`, `disparar` e propriedades de consumo.

### Padrões de projeto

#### Fábrica simples (Simple Factory)

Em `PersistenciaTxt`, os métodos `_criar_componente` e `_criar_arma` leem o
tipo registrado nos dados e instanciam a classe concreta correspondente. Por
exemplo, um registro de arma balística é convertido em um objeto
`ArmaBalistica`. Essa é uma fábrica simples baseada em condicionais; não é uma
implementação separada do padrão Factory Method.

#### Objeto de Acesso a Dados (DAO)

`PersistenciaTxt` também desempenha o papel de um **DAO (Data Access Object)**:
centraliza o acesso aos arquivos, a serialização e a reconstrução dos objetos.
O menu usa operações como `carregar_loadouts`, `salvar_loadout` e
`atualizar_loadout`, sem precisar manipular diretamente os arquivos nem
conhecer os detalhes do JSON.

O DAO é o padrão adicional que pode ser identificado na implementação atual.
Como o enunciado cita padrões adicionais como exemplos, confirme com o professor
se DAO atende à interpretação adotada na disciplina.

## Requisitos

O projeto usa Python 3 e não requer bibliotecas externas.

## Executar

### Pelo CMD

Abra o CMD na pasta `Trabalho_Final` e execute:

```text
python main.py
```

Também é possível iniciar pelo script `executar.cmd`, no CMD ou com duplo
clique no Explorador de Arquivos.

Se o CMD estiver em outra pasta:

```text
cd /d "caminho\para\Trabalho_Final"
python main.py
```

### Pelo PowerShell

Abra o PowerShell na pasta `Trabalho_Final` e execute:

```powershell
python .\main.py
```

### Pelo VS Code

Abra a pasta `Trabalho_Final` no VS Code e use **Run Python File in Terminal**
no arquivo `main.py`.

## Testes e verificações

O projeto ainda não inclui uma suíte automatizada de testes. Os passos abaixo
são **testes manuais de funcionamento**:

1. Inicie o programa e escolha a opção `4` para conferir se os catálogos de
   componentes e armas são exibidos.
2. Escolha `1` e crie uma nave com um nome ainda não utilizado. Selecione
   componentes e armas compatíveis com o tamanho e com os limites mostrados
   pelo programa.
3. Escolha `2`, selecione a nave criada e confirme se os dados exibidos
   correspondem às escolhas feitas.
4. Escolha `3`, selecione a mesma nave, altere um dado e confirme que a
   atualização foi salva.
5. Encerre com `0`, execute novamente e consulte a nave para verificar se os
   dados persistiram.
6. Durante a criação ou atualização, teste uma opção fora do intervalo
   apresentado e confirme que o programa solicita uma entrada válida.

Os loadouts criados ou atualizados durante o teste ficam em
`data/loadouts.txt`. Use um nome de teste exclusivo para não confundir esses
registros com os demais dados.

Para verificar se os arquivos Python compilam sem erros de sintaxe, na pasta
`Trabalho_Final` execute:

```text
python -m compileall main.py model
```

Esse comando verifica a compilação, mas não substitui testes automatizados.

## Dados

Os catálogos e os loadouts ficam na pasta `data`. Os arquivos têm extensão
`.txt`, mas seu conteúdo é estruturado em JSON.

- `componentes.txt`: catálogo de componentes civis, militares e stealth, de
  tamanhos 1 a 4.
- `armas.txt`: catálogo de armas de energia, balísticas e de interdição, de
  tamanhos 1 a 4.
- `loadouts.txt`: naves criadas pelo programa.

## Detalhamento de Aprendizado

Revise e personalize esta seção para refletir sua experiência real antes da
entrega:

- **Dificuldade encontrada:** manter componentes, armas, tamanho e energia da
  nave compatíveis entre si e salvar objetos de tipos diferentes em arquivos.
- **Como resolvi:** concentrei as regras de montagem na classe `Nave` e a
  conversão entre objetos e registros na classe `PersistenciaTxt`.
- **Principal aprendizado:** aplicar encapsulamento, herança e polimorfismo
  para representar componentes e armas especializados, e separar as regras do
  domínio do acesso aos dados.

## Declaração de Uso de IA

Durante o desenvolvimento, foi utilizada a ferramenta **GitHub Copilot** como
apoio. O Copilot ajudou na criação da persistência dos dados em arquivos `.txt`
(com conteúdo estruturado em JSON), forneceu sugestões de funções e auxiliou
na análise de quais padrões de projeto poderiam ser aplicados.

- **Ferramenta:** GitHub Copilot.
- **Modelo:** Copilot Fusion, nível Standard.
- **Partes apoiadas:** persistência dos dados, sugestões de funções e análise
  de possíveis padrões de projeto.
- **Aprendizado com o uso:** as sugestões serviram como apoio para estudar
  alternativas de implementação e os padrões; elas não substituíram a revisão
  nem a compreensão do código.

O uso da ferramenta foi de apoio. Todo o código foi revisado por uma pessoa, e
o criador do projeto declara que se compromete com a integridade, o
funcionamento e a apresentação do trabalho.
