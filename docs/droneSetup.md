# Drone Deployment / Implantação com Drone

> 🇵🇹 Versão portuguesa primeiro · 🇬🇧 English version below

## 🇵🇹 Português (Portugal)

### 🎬 Tutorial em vídeo
**[▶ Ver no YouTube — Como ligar o feed do drone ao dashboard](https://youtu.be/nW5LROCvpNg)**

[![Tutorial NoMoreFogos](https://img.youtube.com/vi/nW5LROCvpNg/maxresdefault.jpg)](https://youtu.be/nW5LROCvpNg)

---

Usar um drone com o NoMoreFogos permite cobrir uma área muito maior do que uma câmara fixa, mas a **maior limitação é conseguir realizar voos regulares de forma legal**. Estamos ainda a desenvolver as aplicações e o ConOps próprios para estes voos — até lá, **a responsabilidade é totalmente sua** quanto ao cumprimento da legislação UAV no seu país (na UE, aplicam-se as regras EASA Open / Specific).

### Ligar um drone DJI ao dashboard
O dashboard ingere vídeo por RTMP. Para fazer streaming a partir de um drone DJI:

1. No comando, abra a aplicação **DJI Fly**.
2. Vá a **Transmissão → Plataformas de Live Streaming → RTMP**.
3. Cole o URL RTMP que aparece no dashboard NoMoreFogos (algo como `rtmp://<ip-do-portatil>/live/drone`).
4. Inicie a transmissão — o dashboard apanha o stream e corre a IA em cima do vídeo em direto.

### Drones recomendados
- **DJI Mini 3** — o que já testámos. Bom compromisso entre preço e qualidade de imagem, e por vezes o preço não anda muito longe do Mini.
- **DJI Mini 4 Pro / Mini 5 Pro** — melhor precisão de RTH (aterragem em pontos mais precisos) e os modelos mais recentes suportam **waypoints**, que é uma alternativa preferível a usar Dronelink ou outras ferramentas externas. Vale a pena considerar para sistemas mais autónomos.

### Modelo de operação (atual)
Nesta fase os voos **não são autónomos**. O fluxo previsto é:

1. Um **piloto remoto** coloca o drone num plano de voo automatizado (waypoints).
2. O piloto mantém-se atento aos avisos que aparecem no comando DJI ou no dashboard NoMoreFogos (porque a IA detetou algo).
3. Se for detetado algo, o piloto decide o que fazer: chamar os bombeiros, aproximar-se para confirmar, tirar uma fotografia para guardar prova, etc.

Está planeada uma aplicação Android que controla o drone e o faz voar autonomamente consumindo diretamente as deteções da IA, mas ainda não está feita.

### Voos totalmente autónomos — onde estamos
Estamos em conversações com um fabricante chinês que desenvolve as **caixas de aterragem e carregamento automático** dos drones, com software para gerir várias unidades. O objetivo final são patrulhas totalmente autónomas, mas **a regulamentação UAV atual não permite voos totalmente autónomos sem um piloto remoto presente e pronto a intervir**, e estamos a trabalhar para perceber o caminho legal.

### Aviso
As operações com drone envolvem riscos reais (pessoas, bens, segurança aérea, privacidade). **A responsabilidade pelos voos realizados com este sistema é exclusivamente sua.** Os autores do NoMoreFogos disponibilizam este software como PoC e não assumem qualquer responsabilidade por incidentes, danos ou infrações legais.

---

## 🇬🇧 English

### 🎬 Video tutorial
**[▶ Watch on YouTube — How to connect the drone feed to the dashboard](https://youtu.be/nW5LROCvpNg)**

[![NoMoreFogos tutorial](https://img.youtube.com/vi/nW5LROCvpNg/maxresdefault.jpg)](https://youtu.be/nW5LROCvpNg)

---

Using a drone with NoMoreFogos lets you cover a much larger area than a fixed camera, but the **biggest constraint is having regular flights performed legally**. We are still developing proper applications and ConOps documents for these flights — until then, **you are fully responsible for complying with the UAV laws in your country** (in the EU, EASA Open / Specific category rules apply).

### Connecting a DJI drone to the dashboard
The dashboard ingests video over RTMP. To stream from a DJI drone:

1. On the remote controller, open the **DJI Fly** app.
2. Go to **Transmission → Live Streaming Platforms → RTMP**.
3. Paste the RTMP URL shown on the NoMoreFogos dashboard (looks like `rtmp://<your-laptop-ip>/live/drone`).
4. Start the stream — the dashboard will pick it up and run the AI on top of the live feed.

### Recommended drones
- **DJI Mini 3** — what we have tested. Good compromise between price and image quality, and pricing isn't always far from the Mini.
- **DJI Mini 4 Pro / Mini 5 Pro** — better RTH precision (lands on more accurate spots) and more recent models support **waypoints**, which is a preferable alternative to using Dronelink or other third-party automation tools. Worth considering if you want a more autonomous setup.

### Operating model (current)
At this stage flights are **not autonomous**. The intended workflow is:

1. A **remote pilot** sets the drone on an automated flight path (waypoints).
2. The pilot stays attentive to warnings appearing either on the DJI remote or on the NoMoreFogos dashboard (because the AI detected something).
3. If something is detected, the pilot decides what to do: call the fire brigade, fly closer for a better look, take a picture to keep evidence, etc.

We have planned an Android app that controls the drone and lets it fly autonomously while consuming AI measurements directly, but it is not built yet.

### Fully autonomous flights — where we are
We are talking to a manufacturer in China that develops **drone-in-a-box** cases (automatic landing + charging) with software to manage multiple drones. The ultimate goal is fully autonomous patrols, but **current UAV regulations do not allow fully autonomous drone flights without a remote pilot present and ready to intervene**, so we are working to understand the path forward.

### Disclaimer
Drone operations carry real risks (people, property, aviation safety, privacy). **You assume full liability** for the flights you perform with this system. The authors of NoMoreFogos provide this software as a PoC and accept no responsibility for any incident, damage or legal infringement.
