# Gerador de QR Codes com Legenda - PET EngComp

Este script automatiza a geração de QR Codes a partir de um arquivo JSON, adicionando validações de segurança e uma legenda visual (ID + Nome do Lugar) na parte inferior da imagem. Ideal para gincanas, eventos de recepção ou sinalização no Centro Tecnológico (CT).

-----

## Pré-requisitos

O script utiliza Python 3 e as bibliotecas **Pillow** (para manipulação de imagem) e **qrcode**.

### Instalação das dependências:

No terminal, execute:

```bash
pip install "qrcode[pil]"
```

*Nota: O script está configurado para buscar fontes no caminho padrão do Linux (`/usr/share/fonts/...`). Caso use Windows ou macOS, o script fará o fallback automático para a fonte padrão do sistema.*

-----

## Estrutura do JSON Esperada

O arquivo JSON de entrada deve conter uma lista de objetos com os seguintes campos:

```json
[
  {
    "validacao": "@PETEngComp",
    "lugar": "Auditório CT-9",
    "desc": "Sua jornada inicia aqui!",
    "dica": "Perto da escada...",
    "dica_prox": "Vá para o café."
  }
]
```

-----

## Como Usar

1.  Salve seus dados em um arquivo (ex: `meus_qrs.json`).
2.  Execute o script passando o caminho do arquivo como argumento:

<!-- end list -->

```bash
python3 script.py meus_qrs.json
```

3.  Os resultados serão salvos na pasta `./qrs/` com o formato `1.png`, `2.png`, etc.

-----

### Créditos
  * **Instituição:** PET Engenharia de Computação - UFES
