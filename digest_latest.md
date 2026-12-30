## Investigação (CV, 3D & AI)

<h3>Investigação (CV, 3D & AI)</h3>

<h4>Towards Open-World Video World Models: A Benchmark for Scene and Object Consistency and Training-Free 3D Guidance</h4>
<ul>
  <li><strong>O que aconteceu:</strong> Foi introduzido um novo benchmark para avaliar modelos de mundo de vídeo em ambientes abertos, comparando a consistência de objetos familiares (vistos no treino) e desconhecidos durante óbitas de câmara a 360 graus.</li>
  <li><strong>Como funciona:</strong> O benchmark utiliza métricas como Reference-View Fidelity (RVF) para comparar vistas geradas com imagens reais e Expected-View Fidelity (EVF) para avaliar consistência sem referências. Propõe ainda um método de orientação 3D sem treino que sintetiza vistas invisíveis e as eleva a um ativo 3D.</li>
  <li><strong>Ponto técnico/polémico:</strong> Revelou-se uma lacuna substancial de familiaridade: embora o fundo seja preservado em 90% das vistas, os objetos são mantidos em apenas 38%, com os objetos familiares a superarem os desconhecidos por margens significativas nas métricas de fidelidade.</li>
  <li><strong>Porque importa:</strong> Para a robótica e condução autónoma, os modelos de mundo precisam de simular ambientes imprevisíveis; esta falha na consistência de objetos em open-world demonstra limitações críticas nos simuladores atuais.</li>
</ul>
<p><a href="https://arxiv.org/abs/2612.45474">Ler fonte completa</a></p>

<h4>Hough Regions for Joining Instance Localization and Segmentation</h4>
<ul>
  <li><strong>O que aconteceu:</strong> Foi proposta uma estrutura unificada que otimiza em simultâneo a deteção de objetos e a segmentação de instâncias, combinando o espaço de Hough com rotulagem bayesiana de campos aleatórios.</li>
  <li><strong>Como funciona:</strong> A abordagem formula a análise do espaço de Hough através de uma função de energia global que integra respostas de classificadores, votos de centros de objetos e consistência de cores, resolvida por um método ganancioso pixel a pixel.</li>
  <li><strong>Ponto técnico/polémico:</strong> O método ignora a supressão de não-máximos (NMS) sensível a parâmetros, que é tipicamente obrigatória em abordagens tradicionais, conseguindo lidar com instâncias sobrepostas e gamas alargadas de articulações e escalas.</li>
  <li><strong>Porque importa:</strong> Une tarefas de visão computadorizada habitualmente tratadas de forma isolada, oferecendo uma solução robusta e computacionalmente eficiente para o entendimento estruturado de cenas.</li>
</ul>
<p><a href="https://arxiv.org/abs/2612.45615">Ler fonte completa</a></p>

<h4>MVAA: A Global Benchmark for Mitral Valve Segmentation Across Multi-modality Cardiac Imaging</h4>
<ul>
  <li><strong>O que aconteceu:</strong> Foi lançado o Mitral Valve Anatomy Analysis (MVAA), um desafio e benchmark multimodal global focado na segmentação da válvula mitral em exames cardíacos.</li>
  <li><strong>Composição técnica:</strong> O dataset integra 1.167 volumes de tomografia computorizada (CT), 175 volumes de ecocardiografia transesofágica tridimensional (3D TEE) e 1.690 fotogramas de vídeo cirúrgico intraoperatório, contando com a participação inicial de dezenas de equipas de investigação.</li>
  <li><strong>Ponto técnico/polémico:</strong> O benchmark resolve a fragmentação anterior da literatura, que se limitava a modalidades de imagem isoladas, permitindo avaliar a robustez de algoritmos de segmentação num ambiente clínico multidisciplinar e heterogéneo.</li>
  <li><strong>Porque importa:</strong> É fulcral para a avaliação anatómica quantitativa, planeamento cirúrgico específico por paciente e orientação intraoperatória em intervenções cardíacas complexas.</li>
</ul>
<p><a href="https://arxiv.org/abs/2612.45707">Ler fonte completa</a></p>

<h4>Leveraging Large Multimodal Models for Road Safety Assessment: Data Mining and Risk Profiling Using Street-Level Imagery</h4>
<ul>
  <li><strong>O que aconteceu:</strong> Desenvolveu-se uma framework para extrair indicadores de segurança rodoviária a partir de imagens ao nível da rua (SVI) utilizando as capacidades zero-shot de Grandes Modelos Multimodais (LMMs).</li>
  <li><strong>Como funciona:</strong> Utiliza uma ontologia de prompts orientada por esquemas para extrair quinze caraterísticas rodoviárias bidirecionais. Estes dados alimentam posteriormente modelos de Machine Learning para prever custos de acidentes e ocorrências de lesões.</li>
  <li><strong>Ponto técnico/polémico:</strong> Ao contrário dos métodos tradicionais dependentes de modelos de visão especializados e pesados, a abordagem demonstra alta escalabilidade com custos de inferência reduzidos e forte interpretabilidade baseada em SHAP.</li>
  <li><strong>Porque importa:</strong> Transforma a gestão proativa da segurança rodoviária, permitindo avaliações de risco preditivas e granulares sem depender exclusivamente de dados históricos de acidentes limitados.</li>
</ul>
<p><a href="https://arxiv.org/abs/2612.45726">Ler fonte completa</a></p>

<h4>SurfInst-GS: Surface-Aligned Contrastive Instance Gaussian Splatting SLAM with Lightweight Semantic Purification and Multi-Plane Editing</h4>
<ul>
  <li><strong>O que aconteceu:</strong> Foi apresentado o SurfInst-GS, um framework SLAM RGB-D baseado em 3D Gaussian Splatting (3DGS) focado em mapeamento de instâncias com vocabulário aberto e edição interativa.</li>
  <li><strong>Como funciona:</strong> Combina o mapeamento alinhado à superfície em tempo real a ~30 FPS com um campo de instâncias contrastivo compacto de 12 dimensões. Em modo offline, purifica a semântica de forma leve (sem recorrer a MLLMs pesados) usando recorte SigLIP2 e fusão de pontuações Z.</li>
  <li><strong>Ponto técnico/polémico:</strong> Resolve o problema clássico do 3DGS de vocabulário aberto, que habitualmente sofre de sobrecarga de memória severa e quedas de desempenho para abaixo de 2 FPS devido à destilação de características de linguagem de alta dimensão em cada gaussiana.</li>
  <li><strong>Porque importa:</strong> Garante uma localização e mapeamento densos e em tempo real com capacidades de edição interativa multiplana, essenciais para a robótica autónoma e realidade aumentada.</li>
</ul>
<p><a href="https://arxiv.org/abs/2612.45777">Ler fonte completa</a></p>

<h4>RobotEQ 4.0: Towards Counterfactual Social Proactive Intelligence in Embodied Agents</h4>
<ul>
  <li><strong>O que aconteceu:</strong> Foi introduzido o RobotEQ 4.0, um benchmark concebido para testar se agentes embebidos respondem adequadamente a alterações contrafactuais relevantes para a decisão em cenários sociais complejos.</li>
  <li><strong>Como funciona:</strong> O benchmark baseia-se numa taxonomia de 20 categorias de intervenção contrafactual e num pipeline de geração de imagens rigorosamente validado, totalizando mais de 4 mil imagens, 63 mil anotações e 14 mil rótulos de ação.</li>
  <li><strong>Ponto técnico/polémico:</strong> A avaliação de 20 modelos demonstrou que os agentes embebidos atuais ainda lutam consideravelmente com a Inteligência Social Proativa (SPI), falhando na perceção e raciocínio de subtis variações contextuais.</li>
  <li><strong>Porque importa:</strong> Desafia a transição da robótica de tarefas puramente mecânicas para uma assistência socialmente apropriada e sensível ao contexto dinâmico em ambientes reais.</li>
</ul>
<p><a href="https://arxiv.org/abs/2612.45889">Ler fonte completa</a></p>

## Modelos & Pesos Abertos

<h3>Modelos & Pesos Abertos</h3>

<h4>Niels Provos on bcrypt, honeypots, AI agents, and imagining how things go wrong</h4>
<ul>
  <li><strong>O que aconteceu:</strong> Uma entrevista aprofundada com Niels Provos, co-criador do algoritmo de hash de palavras-passe bcrypt, abordando o desenvolvimento de código criptográfico e a segurança em sistemas modernos.</li>
  <li><strong>Ponto técnico:</strong> A discussão foca-se na engenharia defensiva, explorando como antecipar falhas catastróficas em sistemas complexos, desde a criação inicial de honeypots até aos desafios atuais de segurança em agentes autónomos de IA.</li>
  <li><strong>Porque importa:</strong> Para um estudante de engenharia em IA, compreender a interseção entre a segurança de infraestruturas, a robustez de agentes inteligentes e a antecipação de vulnerabilidades é crítico no desenvolvimento de sistemas fiáveis.</li>
</ul>
<p><a href="https://blog.github.com/security/niels-provos-on-bcrypt-honeypots-ai-agents-and-imagining-how-things-go-wrong/">Ler fonte completa</a></p>

## Engenharia, Frameworks & Inferência

<h3>Engenharia, Frameworks & Inferência</h3>

<h4>Exigências Excessivas de Acesso Root em Testes Técnicos</h4>
<ul>
  <li>Candidatos a funções de engenharia enfrentam processos de recrutamento onde ferramentas de avaliação remota (como a aplicação desktop da HackerRank) bloqueiam a progressão a menos que sejam concedidas permissões críticas no macOS, incluindo "Full Disk Access", "Screen Recording" e "Accessibility".</li>
  <li>Esta abordagem utiliza um binário proprietário que contorna o isolamento (<em>sandboxing</em>) do sistema operativo para simular uma vigilância rigorosa, levantando sérias questões sobre a invasão de privacidade e a exposição de dados sensíveis locais a terceiros.</li>
  <li>Para um estudante de engenharia e IA, este tópico destaca os riscos de segurança associados a software de monitorização invasivo, tornando crucial o uso de ambientes isolados (como máquinas virtuais ou sistemas descartáveis) para proteger credenciais e dados de investigação.</li>
</ul>
<p><a href="https://news.ycombinator.com/item?id=51090202">Ler fonte completa</a></p>

<h4>Encerramento Preventivo de Serviços Web nas Férias</h4>
<ul>
  <li>Um levantamento recente documenta que dezenas de organizações governamentais, educativas e financeiras em todo o mundo optaram por desligar ou restringir os seus serviços online durante a época festiva devido ao risco acrescido de ciberataques.</li>
  <li>A decisão reflete uma estratégia de mitigação de risco baseada na redução da disponibilidade de equipas técnicas em regime de permanência para responder a incidentes críticos durante períodos de férias prolongadas.</li>
  <li>Para futuros engenheiros focados em infraestruturas e fiabilidade de sistemas, este fenómeno sublinha a vulnerabilidade contínua dos sistemas em produção e a importância de desenhar arquiteturas resilientes e sistemas de deteção automatizados.</li>
</ul>
<p><a href="https://news.ycombinator.com/item?id=51117176">Ler fonte completa</a></p>

<h4>Vulnerabilidade Crítica de Esc Tensão de Privilégios na glibc</h4>
<ul>
  <li>Investigadores descobriram uma falha com 26 anos na biblioteca standard do C (glibc), identificada como CVE-2026-136270, que permite a qualquer utilizador local obter acesso root sem palavra-passe em distribuições major de Linux.</li>
  <li>O problema resulta de uma vulnerabilidade de <em>format string</em> combinada com o tratamento de variáveis de ambiente (`LANGUAGE` e `OUTPUT_CHARSET`), onde entradas maliciosas em codificações como UTF-7 corrompem o fluxo de tratamento de erros no comando `su`.</li>
  <li>No âmbito da engenharia de sistemas e desenvolvimento de infraestruturas de inferência em Linux, este caso demonstra como bugs históricos em componentes fundamentais do sistema operativo continuam a representar vetores de ataque críticos.</li>
</ul>
<p><a href="https://news.ycombinator.com/item?id=51109070">Ler fonte completa</a></p>

## Notícias Gerais & Polémicas de AI

<h3>XPeng aposta em robótica humanóide com foco em IA física</h3>
<ul>
  <li>O fundador e CEO da XPeng, He Xiaopeng, revelou que espera que o negócio de robótica humanóide da empresa gere mais lucro do que a divisão automóvel dentro de três a quatro anos, com a produção em massa do robô IRON prevista para janeiro de 2027.</li>
  <li>Do ponto de vista técnico, cerca de 75% das tecnologias desenvolvidas para os automóveis autónomos são reutilizadas nos robôs, partilhando uma arquitetura de IA física subyacente, infraestrutura de computação e sistemas de visão-linguagem-ação (VLA).</li>
  <li>Esta transição é relevante porque demonstra a convergência prática entre a condução autónoma e a robótica bípede, provando como a investigação em perceção e planeamento de trajetória pode ser transferida transversalmente para diferentes fatores de forma mecânica.</li>
</ul>
<p><a href="https://techcrunch.com/2026/12/29/xpeng-ceo-says-humanoid-robots-could-become-more-profitable-than-its-cars/">Ler fonte completa</a></p>

<h3>Nvidia e o futuro incerto das empresas "neocloud"</h3>
<ul>
  <li>As empresas conhecidas como neoclouds — que compõem o ecossistema que adquire chips da Nvidia para alugar poder computacional a programadores de IA — enfrentam um ano de 2027 altamente tumultuoso.</li>
  <li>Esta infraestrutura de suporte cresceu impulsionada por investimentos diretos e forte apoio financeiro da própria Nvidia em várias startups do setor, criando uma cadeia de dependência profunda no fornecimento de hardware e computação de alta performance.</li>
  <li>O tópico é crucial para a área de Computer Vision e AI em geral, uma vez que a viabilidade financeira e operacional destas nuvens especializadas dita diretamente os custos e a acessibilidade de recursos para treinar modelos pesados.</li>
</ul>
<p><a href="https://www.theverge.com/ai-artificial-intelligence/1063028/nvidia-neocloud-coreweave-financing">Ler fonte completa</a></p>

<h3>Balanço de 2026 destaca crise contínua na segurança de IA</h3>
<ul>
  <li>O ano de 2026 ficou marcado por falhas e incidentes recorrentes de cibersegurança e segurança em inteligência artificial, com novas vulnerabilidades e divulgações a surgir de forma constante ao longo dos meses.</li>
  <li>Tecnicamente, este cenário evidenciou as fragilidades estruturais na robustez dos modelos atuais face a ataques adversariais e falhas de alinhamento, elevando o papel crítico das auditorias de segurança independentes.</li>
  <li>Importa monitorizar estas tendências porque ilustram a urgência de colmatar a distância entre o ritmo acelerado de desenvolvimento de aplicações de IA e a implementação de salvaguardas e metodologias de mitigação de riscos eficazes.</li>
</ul>
<p><a href="https://www.theverge.com/ai-artificial-intelligence/1061417/ai-security-hugging-face-openai-anthropic">Ler fonte completa</a></p>

<h3>Google remove funcionalidade de câmara baseada em IA na linha Pixel</h3>
<ul>
  <li>A Google decidiu eliminar a funcionalidade "Camera Coach", introduzida para ajudar os utilizadores a capturar melhores fotografias através de inteligência artificial nos dispositivos Pixel 10 e Pixel 11, com remoção automática agendada para o final de janeiro.</li>
  <li>Esta decisão afeta diretamente ferramentas integradas na aplicação de câmara que dependem de modelos de visão computacional em tempo real para avaliar enquadramentos e sugerir melhorias estéticas ou técnicas na captação de imagem.</li>
  <li>Para estudantes da área, serve como estudo de caso prático sobre os desafios de produto na gestão do ciclo de vida de funcionalidades de IA no "edge", onde restrições de desempenho, utilidade real ou custos computacionais podem ditar o cancelamento de ferramentas promovidas no lançamento.</li>
</ul>
<p><a href="https://www.theverge.com/tech/1063485/google-pixel-ai-removes-camera-coach-feature">Ler fonte completa</a></p>

<h3>Polémica em torno das declarações privadas do chefe de IA da Meta</h3>
<ul>
  <li>Alexandr Wang, diretor de IA da Meta, viu gravadas e divulgadas declarações feitas num evento privado onde apontava que a IA ultrapassará as capacidades humanas e levantava cenários de disrupção socioeconómica profunda e reestruturação do trabalho.</li>
  <li>Embora o responsável tenha posteriormente pedido desculpa pelo tom informal utilizado para descrever as limitações cognitivas humanas, as suas palavras contrastam abertamente com o discurso público corporativo mais otimista promovido pela liderança da empresa.</li>
  <li>O debate é relevante por expor as divergências internas na indústria tecnológica quanto ao impacto do desemprego tecnológico a longo prazo e a velocidade de adoção de sistemas de IA altamente autónomos.</li>
</ul>
<p><a href="https://www.theverge.com/ai-artificial-intelligence/1063402/meta-ai-alexandr-wang-recording">Ler fonte completa</a></p>
