# Water Level Control (Controle de Níveis de Água)

## Descrição
O script `wlc.py` simula o controle de níveis de água em um reservatório, exibindo mensagens correspondentes a diferentes níveis de água. Ele utiliza cores para destacar os níveis e fornece alertas visuais para situações críticas, estáveis e de transbordo.

## Funcionalidades Principais

1. **Mensagens de Nível de Água:**
   - O script exibe mensagens específicas para cada nível do reservatório, desde "Muito baixo" até "Muito alto".

2. **Cores Indicativas:**
   - Utiliza a biblioteca `colorama` para exibir mensagens coloridas, facilitando a identificação visual dos níveis:
     - Vermelho para níveis críticos.
     - Amarelo para atenção necessária.
     - Verde para situação estável.
     - Ciano para monitoramento constante.
     - Azul para alerta de transbordo.

3. **Simulação de Enchimento e Esvaziamento:**
   - O script simula o enchimento e esvaziamento do reservatório em um loop contínuo, alternando entre os níveis de água.

4. **Fallback para Ausência de `colorama`:**
   - Caso a biblioteca `colorama` não esteja instalada, o script ainda funciona, mas sem as cores.

## Como Usar

1. Certifique-se de ter o Python instalado em sua máquina.
2. Instale a biblioteca `colorama` (opcional para suporte a cores):
   ```bash
   pip install colorama
   ```
3. Execute o script:
   ```bash
   python wlc.py
   ```

## Estrutura do Código

- **Mensagens e Cores:**
  - As mensagens para cada nível estão armazenadas em uma lista (`msg`).
  - As cores correspondentes estão mapeadas em um dicionário (`cores`).

- **Função `cor_msg(waterLvl)`:**
  - Retorna a cor correspondente ao nível de água atual.

- **Loop Principal:**
  - Simula o enchimento (níveis 1 a 5) e o esvaziamento (níveis 5 a 1) do reservatório, com um intervalo de 2 segundos entre cada nível.

## Requisitos

- Python 3.6 ou superior.
- Biblioteca `colorama` (opcional para suporte a cores).

## Autor
Este script foi desenvolvido como parte de um exercício prático para simular o controle de níveis de água em um reservatório.