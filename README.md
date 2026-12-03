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
- Validar tamanho, quantidade de armas, componentes obrigatórios e consumo de
  energia.
- Persistir catálogos e loadouts na pasta `data`.

## Organização e conceitos de POO

- `main.py`: menu e interação com o usuário.
- `model/nave.py`: classe `Nave` e regras de montagem e validação.
- `model/componentes.py`: classe-base `Componente` e componentes especializados
  (`PowerPlant`, `Cooler`, `Shield`, `Radar` e `MotorDeDobra`).
- `model/armas.py`: classe-base `Arma` e armas especializadas
  (`ArmaEnergia`, `ArmaBalistica` e `ArmaInterdicao`).
- `model/enums.py`: enumerações para fabricantes, tipos e classes.
- `model/persistencia_txt.py`: leitura e gravação dos dados nos arquivos.

Os pilares da Programação Orientada a Objetos aparecem da seguinte forma:

- **Abstração:** `Nave`, `Componente` e `Arma` representam conceitos do
  domínio; `Componente` e `Arma` concentram características comuns.
- **Encapsulamento:** os atributos dos objetos são mantidos privados e
  disponibilizados por propriedades e métodos.
- **Herança:** tipos específicos de componentes e armas herdam suas
  características das respectivas classes-base.
- **Polimorfismo:** as classes especializadas implementam comportamentos
  próprios, como `exibir_dados`, `disparar` e propriedades de consumo.

## Padrões de projeto

É possível observar uma **fábrica simples (Simple Factory)** na criação de
componentes e armas em `PersistenciaTxt`: os métodos `_criar_componente` e
`_criar_arma` usam o tipo registrado nos dados para instanciar a classe
concreta correspondente.

Esse comportamento é uma fábrica simples baseada em condicionais; não é uma
implementação separada do padrão Factory Method. Até o momento, não há um
segundo padrão de projeto claramente implementado no código. Portanto, para
atender integralmente ao requisito de dois padrões, será necessário implementar
e documentar um padrão adicional. **Strategy** pode ser uma opção para
encapsular regras de cálculo ou validação que possam variar; **State** também
é uma possibilidade caso a nave venha a ter estados e transições definidos.
Essas opções são sugestões, não funcionalidades presentes atualmente.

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
  nave compatíveis entre si.
- **Como resolvi:** centralizei as validações na classe `Nave` e validei as
  entradas do usuário antes de salvar o loadout.
- **Principal aprendizado:** aplicar encapsulamento, herança e polimorfismo
  para representar diferentes tipos de componentes e armas, mantendo suas
  regras específicas.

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
