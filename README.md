# NoMoreFogos — Open Source

> ⚠️ **Aviso legal / Disclaimer:** Este projeto é fornecido "tal como está", sem qualquer garantia. Os autores **não se responsabilizam** por qualquer uso indevido, dano, prejuízo ou infração legal (incluindo legislação aeronáutica, de privacidade ou de proteção de dados) decorrente da utilização deste software ou hardware associado. **Cada utilizador assume total responsabilidade** pelo cumprimento da legislação aplicável no seu país. / This project is provided "as is", without warranty of any kind. The authors **take no responsibility** for any misuse, damage or legal infringement (including aviation, privacy or data protection laws) arising from the use of this software or associated hardware. **Each user assumes full liability** for compliance with applicable law in their jurisdiction.

---

## 🇵🇹 Português (Portugal)

### 🎬 Tutorial em vídeo
**[▶ Ver no YouTube — Como usar o dashboard com o feed do drone](https://youtu.be/nW5LROCvpNg)**

[![Tutorial NoMoreFogos](https://img.youtube.com/vi/nW5LROCvpNg/maxresdefault.jpg)](https://youtu.be/nW5LROCvpNg)

---

Olá e bem-vindo ao repositório do **NoMoreFogos**, onde iremos lançar a versão mais recente do código do nosso sistema para que possa construir o seu próprio. Por agora o sistema ainda está numa fase muito inicial e tudo é mais uma **Prova de Conceito (PoC)** do que um produto final.

Este sistema é essencialmente uma **IA treinada com a base de dados D-Fire** ([Pedrobiu D-Fire dataset](https://github.com/gaiasd/DFireDataset)), treinada no Kaggle através do notebook disponível em [`training/fire_smoke_detection_training.ipynb`](training/fire_smoke_detection_training.ipynb). Esse notebook será atualizado com o código exato utilizado.

Para além da IA, foi também desenvolvida uma **app simples** para correr localmente num computador ou num pequeno sistema (como um Raspberry Pi 4 ou 5) que recebe o feed de vídeo de uma câmara ou drone, corre a IA por cima e produz **avisos áudio** sempre que ocorre uma deteção.

Temos planos para expandir o sistema com envio de SMS ou emails (para cenários mais remotos), métricas adicionais como posição, ou envio de imagem da deteção, mas por agora seria muito interessante poder ter este sistema testado e, com base no feedback dos utilizadores, fazê-lo crescer.

### Como instalar
1. Faça download (ou clone) deste repositório.
2. Entre em `dashboard/` e execute **`start.bat`**.
3. Se aparecer algum erro, tente resolvê-lo com a ajuda do ChatGPT — se necessário, envie um email para **nomorefogos@gmail.com**.

O dashboard cria um servidor **RTMP** que, por agora, é o único método de ingestão de vídeo na app. Há intenção de suportar outros métodos (como câmaras Tapo para implantação fixa), mas mais uma vez o feedback dos utilizadores irá guiar os próximos passos.

### Documentação adicional
- 📡 **[docs/remoteFixed.pt.md](docs/remoteFixed.pt.md)** — como montar um sistema fixo remoto (raspberry pi, câmara, alimentação por bateria/painel solar, conectividade 4G).
- 🚁 **[docs/droneSetup.pt.md](docs/droneSetup.pt.md)** — como ligar um drone DJI ao dashboard via RTMP, modelos recomendados e considerações legais.

### Estrutura do repositório
```
nomorefogos-opensource/
├── dashboard/        # App Flask com servidor RTMP e overlay da IA
│   ├── app.py
│   ├── start.bat     # Arranque rápido (Windows)
│   ├── requirements.txt
│   └── templates/
├── training/         # Notebook de treino (Kaggle)
│   └── fire_smoke_detection_training.ipynb
├── models/           # Pesos pré-treinados
│   └── best_nano_v1.pt
├── inference.py      # Script standalone de inferência
├── best_nano_v1.pt   # Modelo carregado por defeito pelo dashboard
└── docs/             # Guias de instalação remota e drone
```

### Contacto
📧 **nomorefogos@gmail.com** · 🌐 [nomorefogos.pt](https://nomorefogos.pt)

---

## 🇬🇧 English

### 🎬 Video tutorial
**[▶ Watch on YouTube — How to use the dashboard with the drone feed](https://youtu.be/nW5LROCvpNg)**

[![NoMoreFogos tutorial](https://img.youtube.com/vi/nW5LROCvpNg/maxresdefault.jpg)](https://youtu.be/nW5LROCvpNg)

---

Hi and welcome to the **NoMoreFogos** repository, where we will be releasing the latest codebase of our system so that you can build your own. For now the system is still in a very early stage and everything is more of a **Proof of Concept (PoC)** than a finished product.

This system is mainly an **AI trained with the D-Fire dataset** ([D-Fire dataset on GitHub](https://github.com/gaiasd/DFireDataset)) that was trained on Kaggle using the notebook available at [`training/fire_smoke_detection_training.ipynb`](training/fire_smoke_detection_training.ipynb). That notebook will be updated with the exact code that was used.

Besides the AI, a **simple app** was also developed to be run locally on a computer or a small system (like a Raspberry Pi 4 or 5) that can take the video feed of a camera or drone, run the AI over it and create **audio warnings** on detections that might occur.

We have plans to expand this system to send text messages or emails for more remote settings, add other metrics like position, or send an image of the detection — but for now it would be really interesting to be able to have this system tested and, from user feedback, grow it.

### How to set it up
1. Download (or clone) this repository.
2. Open the `dashboard/` folder and run **`start.bat`**.
3. If any error appears, try solving it with ChatGPT — if needed, just send an email to **nomorefogos@gmail.com**.

The dashboard creates an **RTMP** server which is, for now, the only method of ingesting a video feed into the app. There are intentions to support others (like Tapo cameras for fixed deployments), but once again user feedback will help guide the more urgent next steps.

### Additional documentation
- 📡 **[docs/remoteFixed.md](docs/remoteFixed.md)** — how to set up a remote fixed deployment (raspberry pi, outdoor camera, power options, 4G connectivity).
- 🚁 **[docs/droneSetup.md](docs/droneSetup.md)** — how to connect a DJI drone to the dashboard via RTMP, recommended models and legal considerations.

### Repository layout
```
nomorefogos-opensource/
├── dashboard/        # Flask app with RTMP server and AI overlay
│   ├── app.py
│   ├── start.bat     # One-click launcher (Windows)
│   ├── requirements.txt
│   └── templates/
├── training/         # Training notebook (Kaggle)
│   └── fire_smoke_detection_training.ipynb
├── models/           # Pre-trained weights
│   └── best_nano_v1.pt
├── inference.py      # Standalone inference script
├── best_nano_v1.pt   # Default model loaded by the dashboard
└── docs/             # Remote-fixed and drone deployment guides
```

### Contact
📧 **nomorefogos@gmail.com** · 🌐 [nomorefogos.pt](https://nomorefogos.pt)

---

### Dataset citation
Pedro Vinícius A. B. de Venâncio, Adriano C. Lisboa, Adriano V. Barbosa: *An automatic fire detection system based on deep convolutional neural networks for low-power, resource-constrained devices.* D-Fire dataset — https://github.com/gaiasd/DFireDataset
