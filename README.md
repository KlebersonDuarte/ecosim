# EcoSim — simulador de ecossistema

EcoSim mostra um mundo 2D simples. Pontos verdes são plantas; círculos amarelos são animais. Os animais gastam energia ao longo do tempo, movem-se, comem plantas e podem gerar descendentes quando têm energia suficiente. O modelo é intencionalmente simples: serve para observar regras e consequências, não é uma representação científica fiel de um ecossistema real.

## Preparação no Windows

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -e .
ecosim
```

Se o terminal não reconhecer `python`, tente `py`. No PowerShell, o comando que configura `$env:PYTHONPATH` vale apenas para a janela atual.

## Controles
- Espaço: pausar/continuar.
- R: reiniciar com a mesma seed.
- `+` e `-`: mudar velocidade.
- Esc: fechar.

## Como as partes se comunicam

`main.py` é responsável pela janela e pelos eventos de teclado. `World` é o modelo: guarda as plantas, animais e o número do ciclo. Cada vez que `world.tick()` é chamado, o estado evolui. No final do loop, a interface desenha o estado atual. O modelo não importa Pygame; por isso podemos testar as regras sem abrir uma janela.

### Entidades e dados

`Animal` tem `x`, `y`, `energy` e `age`. `Plant` representa posição de planta, embora o protótipo guarde as plantas como um `set` de coordenadas para consultar e remover rapidamente. Uma coordenada `(x, y)` identifica uma célula da grade.

### Como funciona um ciclo
1. Cada animal envelhece e gasta energia.
2. O animal tenta mover-se para uma célula válida não ocupada.
3. Se houver planta na célula, come e recebe energia.
4. Animais com energia alta podem reproduzir-se.
5. Animais sem energia ou velhos demais são removidos.
6. Algumas plantas novas crescem.

## Pastas

- `src/ecosim/entities.py`: dados das entidades.
- `src/ecosim/world.py`: regras da simulação.
- `src/ecosim/main.py`: janela Pygame, desenho, eventos e controles.
- `tests/test_world.py`: testes do modelo independente da interface.

## Testes

```powershell
pip install -e ".[dev]"
pytest
```

## Ideias de evolução

Adicione predadores com dieta e velocidade próprias; transforme a reprodução em regra configurável; registre o histórico populacional; permita alterar a seed e o tamanho do mapa; implemente necessidades diferentes como fome, idade e taxa de reprodução. Faça uma mudança por vez e observe seu efeito.
