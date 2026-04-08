# Remote Fixed Deployment / Implantação Remota Fixa

> 🇵🇹 Versão portuguesa primeiro · 🇬🇧 English version below

## 🇵🇹 Português (Portugal)

Uma implantação "remota fixa" é um nó NoMoreFogos que vigia uma única área 24/7 a partir de um local fixo — tipicamente o topo de um monte, um posto de vigia ou a berma de uma propriedade florestal. A maior limitação é a **alimentação**: o sistema tem de estar permanentemente ligado.

### Opção A — Ligação à rede elétrica (recomendada sempre que possível)
Se houver uma tomada perto da câmara, esta é de longe a opção mais simples e mais barata.

| Componente | Sugestão | Preço aprox. |
|---|---|---|
| Computação | Raspberry Pi 5 (8 GB) **ou** um portátil que já tenha | ~120 € |
| Câmara IP exterior (RTMP / RTSP) | Qualquer câmara exterior PoE/Wi-Fi decente | ~120 € |
| Router 4G (para envio de alertas) | GL.iNet **Spitz** (muito fiável, já testado) | ~200 € |
| Gestão remota | NanoKVM (permite reiniciar/controlar o sistema via 4G) | ~50 € |
| **Total** | | **~490 €** |

Funcionamento:
1. Aponte a câmara para a área a vigiar e ligue-a à rede local.
2. Corra o dashboard (`start.bat`) no Pi/portátil e introduza o URL da câmara no RTMP.
3. A IA corre **localmente** no Pi/portátil — não é precisa cloud.
4. Os alertas saem por **rádio** (se tiver uma base perto) ou pelo router **4G** (SMS/email — planeado).
5. O NanoKVM é altamente recomendado: se o sistema bloquear, pode reiniciá-lo remotamente pela ligação 4G sem ter de subir ao monte.

### Opção B — Bateria + painel solar (quando não há tomada)
É viável, mas significativamente mais cara e mais trabalhosa de instalar.

| Componente | Sugestão | Preço aprox. |
|---|---|---|
| 3 × baterias 100 Ah | LiFePO4 (12 V) | ~2 400 € |
| Controlador Victron MPPT 100/75 | — | ~180 € |
| Painel(éis) solar(es) 400 W | Monocristalino | ~250 € |
| Inversor / conversor DC-DC, fusíveis, disjuntores | — | ~250 € |
| Caixas IP, cablagem, suportes, parafusaria | — | ~400 € |
| Mão de obra de instalação (opcional) | — | ~500 € |
| **Total (apenas o sistema de energia)** | | **~4 000 €** |

A isto acresce o computador, a câmara e o router 4G da Opção A.

### Notas
- O processamento é **local**. Nenhum vídeo sai do equipamento exceto se reencaminhar explicitamente os alertas.
- O sistema é uma PoC — por favor teste e dê-nos feedback do que funciona e do que não funciona.
- **A responsabilidade é totalmente sua** quanto ao cumprimento da legislação local sobre videovigilância, proteção de dados e licenciamento de rádio.

---

## 🇬🇧 English

A "remote fixed" deployment is a NoMoreFogos node that watches a single area 24/7 from a fixed location — typically a hilltop, a watchtower or the edge of a forest plot. The biggest constraint is **power**: the system needs to be on permanently.

### Option A — Mains power (recommended when available)
If you have an electrical outlet anywhere near the camera, this is by far the easiest and cheapest option.

| Component | Suggestion | Approx. price |
|---|---|---|
| Compute | Raspberry Pi 5 (8 GB) **or** any spare laptop | ~120 € |
| Outdoor IP camera (RTMP / RTSP) | Any decent outdoor PoE/Wi-Fi cam | ~120 € |
| 4G router (for warnings out) | GL.iNet **Spitz** series (very reliable, tested) | ~200 € |
| Remote management | NanoKVM (lets you reboot / control the box over 4G) | ~50 € |
| **Total** | | **~490 €** |

Workflow:
1. Point the camera at the area to monitor and connect it to the local network.
2. Run the dashboard (`start.bat`) on the Pi/laptop and feed the camera URL into the RTMP ingest.
3. The AI runs **locally** on the Pi/laptop — no cloud needed.
4. Warnings go out either by **radio** (if you have a base station nearby) or via the **4G** router (SMS/email — planned).
5. The NanoKVM is highly recommended: if the system hangs, you can hard-reboot it remotely over the 4G link without driving up the hill.

### Option B — Battery + solar (when there is no outlet)
Feasible but significantly more expensive and more work to install.

| Component | Suggestion | Approx. price |
|---|---|---|
| 3 × 100 Ah batteries | LiFePO4 (12 V) | ~2 400 € |
| Victron MPPT 100/75 charge controller | — | ~180 € |
| 400 W solar panel(s) | Monocrystalline | ~250 € |
| DC-DC converter / inverter, fuses, breakers | — | ~250 € |
| IP-rated enclosures, cabling, mounts, hardware | — | ~400 € |
| Installation labour (optional) | — | ~500 € |
| **Total (energy system only)** | | **~4 000 €** |

Add the compute + camera + 4G router from Option A on top of that.

### Notes
- Processing is **local**. No video leaves the box unless you explicitly forward warnings.
- The system is a PoC — please test it and report back what works and what doesn't.
- **You are fully responsible** for complying with local laws on surveillance, data protection and any radio licensing.

