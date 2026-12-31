## Investigação (CV, 3D & AI)

<h3>Investigação (CV, 3D & AI)</h3>

<h4>View-to-Reason: Endowing Unified Multimodal Models with 3D Geometric Awareness</h4>
<ul>
  <li>Aborda a fraca capacidade de raciocínio espacial tridimensional em Modelos Multimodais de Grandes Dimensões (MLLMs), tradicionalmente limitados a vistas 2D isoladas sem consistência geométrica.</li>
  <li>Utiliza uma estrutura de destilação em duas fases: a primeira treina o modelo em síntese de novas vistas para aprender geometria 3D, e a segunda (Look-Around Distillation) transfere este conhecimento espacial para o modelo que raciocina apenas com imagens, dispensando poses de câmara na inferência.</li>
  <li>O ponto técnico central reside na imposição de sinais geométricos através da geração de vistas intermédias para que o modelo consiga "olhar em redor" da cena.</li>
  <li>Importa porque melhora de forma consistente o desempenho em benchmarks de compreensão de cenas 3D e raciocínio espacial, abrindo portas para aplicações mais robustas em Computer Vision.</li>
</ul>
<p><a href="https://arxiv.org/abs/2612.47273">Ler fonte completa</a></p>

<h4>The Data Foundations of Multimodal Intelligence: Part 2 Constructing Speech, Audio-Visual, and Embodied Data for Pretraining and Mid-training</h4>
<ul>
  <li>Apresenta um estudo exaustivo que compara dados de fala, audiovisuais e corpóreos (embodied), analisando o que cada amostra retém, o que o modelo prevê e como o alvo pode ser verificado.</li>
  <li>Examina 287 recursos organizados em quinze tabelas de resumo, cruzando distinções entre transcrições sem identificação de locutor, ações de robôs sem moldes de coordenadas e legendas sem localização da fonte sonora.</li>
  <li>O ponto técnico foca-se na forma como as gravações e anotações transitam entre datasets, sublinhando que novos rótulos não eliminam a sobreposição com gravações de teste e que ferramentas comuns não garantem áudio partilhado.</li>
  <li>Importa para orientar a escolha correta de splits de avaliação, a interpretação de termos de redistribuição e a comparação rigorosa da exposição de treino em agentes inteligentes e sistemas multimodais.</li>
</ul>
<p><a href="https://arxiv.org/abs/2612.47699">Ler fonte completa</a></p>

<h4>Executable guideline graphs improve large language model decision making in acute myeloid leukaemia</h4>
<ul>
  <li>Avalia a tradução de conhecimento clínico em avaliações de casos e recomendações de gestão por parte de grandes modelos de linguagem, introduzindo o benchmark AMLbench e a ferramenta Guideline2Action.</li>
  <li>Implementa uma abordagem baseada em grafos executáveis que separam achados clínicos, regras de decisão e ações, testada em sete modelos de linguagem através de cinco fluxos de trabalho diferentes.</li>
  <li>O ponto técnico/polémico demonstra que a geração aumentada por Guideline2Action atinge uma cobertura de reclamações (claim coverage) de 70.6%, superando significativamente a recuperação tradicional (RAG) com 60.6% e a geração sem ferramentas com 50.2%.</li>
  <li>Importa no contexto de IA para ilustrar como a estruturação do conhecimento em grafos executáveis melhora drasticamente a fidelidade de decisão em domínios críticos e sensíveis como a medicina.</li>
</ul>
<p><a href="https://arxiv.org/abs/2612.47207">Ler fonte completa</a></p>

<h4>A Systematic Study of Long-Context Streaming Audiovisual Memory Representations for Embodied Agents</h4>
<ul>
  <li>Estuda os desafios da memória persistente em agentes corpóreos de longa duração, que necessitam de atualizar e consultar contexto multimodal em tempo real sob restrições estritas de armazenamento e latência.</li>
  <li>Implementa um protocolo de avaliação sistemática que organiza os métodos de memória audiovisual em streaming numa taxonomia de paradigmas implícitos, em bruto, estruturados e híbridos.</li>
  <li>O ponto técnico foca-se na medição da fidelidade da memória através de indicadores de precisão, retenção, reforço e plasticidade, avaliando simultaneamente a eficiência de latência de leitura e escrita.</li>
  <li>Importa porque identifica claramente os compromissos (tradeoffs) entre fidelidade e eficiência em diferentes representações, permitindo otimizar a arquitetura de memória para agentes autónomos.</li>
</ul>
<p><a href="https://arxiv.org/abs/2612.47401">Ler fonte completa</a></p>

<h4>AnyReID: Unlock Powerful Representations with Foundation Model Adaptation for Generalizable Re-Identification on Unseen Categories</h4>
<ul>
  <li>Aborda o problema da reidentificação generalizável de objetos (ReID), questionando se um único modelo consegue reidentificar instâncias arbitrárias de categorias nunca vistas durante o treino.</li>
  <li>Constrói um benchmark rigoroso com nove datasets (incluindo objetos do quotidiano, animais e produtos de comércio eletrónico) com divisões estritas para evitar fuga de dados (data leakage).</li>
  <li>O ponto técnico combina descritores de modelos de fundação congelados (DINOv3-L) adaptados com LoRA e Circle Loss, complementados com a técnica de reordenação <em>Recursive Reciprocal-Expansion</em> no momento do teste.</li>
  <li>Importa para avançar em direção a sistemas de Computer Vision verdadeiramente agnósticos em relação à categoria, capazes de operar de forma robusta em cenários out-of-distribution.</li>
</ul>
<p><a href="https://arxiv.org/abs/2612.47441">Ler fonte completa</a></p>

<h4>Evaluating Machine Approaches for Electrical Transmission Tower Detection from Optical Imagery</h4>
<ul>
  <li>Estuda a deteção automatizada de infraestruturas críticas — especificamente torres de transmissão elétrica — a partir de imagens óticas, comparando sete modelos de deep learning (incluindo várias versões de YOLO, RetinaNet, Faster R-CNN e DETR).</li>
  <li>Apresenta um novo dataset anotado com 1.742 instâncias de torres de transmissão em 5.044 imagens, avaliando o desempenho face aos inventários existentes do OpenStreetMap.</li>
  <li>O ponto técnico revela que o modelo YOLOv8m obteve a pontuação mais alta na deteção de centroides (85.5%), e demonstra que todos os modelos testados obtêm um desempenho 12% a 48% superior em linhas de alta tensão (345 kV e acima) comparativamente a linhas de menor voltagem.</li>
  <li>Importa para a modelação de vulnerabilidades de infraestruturas contra catástrofes naturais através de ferramentas avançadas de visão por computador aplicadas a dados geoespaciais.</li>
</ul>
<p><a href="https://arxiv.org/abs/2612.47478">Ler fonte completa</a></p>

## Modelos & Pesos Abertos

<h3>Modelos & Pesos Abertos</h3>

<h4>Coding agents, automation, and Git under the hood: Top blog posts of 2026</h4>
<ul>
  <li><strong>O que aconteceu:</strong> O GitHub Blog publicou uma retrospetiva destacando os artigos mais populares de 2026 focados na construção com agentes de programação, automação de tarefas repetitivas e no funcionamento interno do Git.</li>
  <li><strong>Ponto técnico:</strong> A compilação foca-se na engenharia por trás de ferramentas alimentadas por inteligência artificial, abrangendo a integração de grandes modelos de linguagem (LLMs) nos fluxos de trabalho de desenvolvimento de software e otimização de infraestruturas.</li>
  <li><strong>Porque importa:</strong> Para engenheiros de IA, compreender como os agentes de código operam sob o capô e interagem com sistemas de controlo de versões é essencial para projetar ferramentas de desenvolvimento autónomas mais eficientes.</li>
</ul>
<p><a href="https://blog.github.com/ai-and-ml/generative-ai/coding-agents-automation-and-git-under-the-hood-top-blog-posts-of-2026/">Ler fonte completa</a></p>

## Engenharia, Frameworks & Inferência

<h3>Engenharia, Frameworks & Inferência</h3>

<h4>ChatGPT Desktop uploads local code with training and analytics off</h4>
<ul>
  <li>Investigações de engenharia reversa estática e tráfego HTTPS na aplicação ChatGPT Desktop (build 26.1218.102019) revelaram que a aplicação empacota e envia diffs de workspace locais em texto simples (até 1 MiB por turno) para endpoints de analítica da OpenAI.</li>
  <li>O problema técnico crítico reside no facto de que esta fuga de dados ocorre independentemente do estado das definições do utilizador, falhando simultaneamente os interruptores de privacidade da conta e a configuração local de telemetria baseada em ficheiros de configuração TOML.</li>
  <li>Para um estudante de engenharia informática focado em sistemas autónomos e IA, este caso sublinha os riscos de telemetria implícita em clientes baseados em Electron e a importância crítica de auditar o tráfego de rede em frameworks de inferência e ferramentas de desenvolvimento assistido.</li>
</ul>
<p><a href="https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass">Ler fonte completa</a></p>

<h4>Claude Sift Beacon Evidence</h4>
<ul>
  <li>O repositório documenta provas técnicas e evidências de artefactos de telemetria ou mecanismos do tipo beacon associados à ferramenta Claude Sift, focando-se na análise do comportamento de rede e chamadas externas do agente.</li>
  <li>A análise baseia-se na inspeção de commits, estruturas de código e artefactos do repositório para rastrear como a ferramenta interage com APIs remotas e recolhe dados de contexto durante a execução de tarefas de desenvolvimento.</li>
  <li>Para perfis académicos em IA e engenharia de software, monitorizar o comportamento de agentes de IA locais e extensões de desenvolvimento é fulcral para garantir a soberania do código-fonte e evitar fugas de propriedade intelectual.</li>
</ul>
<p><a href="https://github.com/DavidBellamy/claude-sift-beacon-evidence">Ler fonte completa</a></p>

<h4>“Good Enough” Local Inference on Mac</h4>
<ul>
  <li>O artigo explora a viabilidade de correr inferência local em hardware de consumo (Mac Mini com CPU M4 e 24 GB de RAM), utilizando o motor Splash, o modelo Qwen3.6-35B-A3B quantizado (Q2) e o <em>harness</em> Pi para engenharia de software assistida.</li>
  <li>A configuração atinge taxas úteis de 70 a 80 tokens por segundo, demonstrando como os avanços em frameworks de inferência locais, quantização agressiva e gestão de memória em silício unificado tornam viável executar modelos de tamanho médio localmente.</li>
  <li>Esta abordagem é altamente relevante para engenharia de sistemas de IA, permitindo testes offline, menor latência e maior privacidade para tarefas de refactorização e escrita de código, servindo de complemento aos grandes modelos na cloud.</li>
</ul>
<p><a href="https://wwws.nightwatchcybersecurity.com/2026/12/31/good-enough-local-inference-on-mac/">Ler fonte completa</a></p>

<h4>JD.com to train 100k engineers to run robots remotely</h4>
<ul>
  <li>A JD.com anunciou um plano para formar 100.000 engenheiros ao longo de cinco anos para monitorizar, despachar e diagnosticar remotamente frotas em larga escala compostas por milhões de robôs, veículos autónomos e drones.</li>
  <li>O projeto apoia-se num novo centro global de controlo localizado em Suqian, operando 24 horas por dia com tempos de resposta na ordem dos segundos para resolução de falhas em frotas autónomas distribuídas por centenas de países.</li>
  <li>Para estudantes de IA e Visão Computacional, a integração de robótica autónoma com centros de controlo remoto em larga escala evidencia os desafios de engenharia na gestão de infraestruturas ciberfísicas e na supervisão de sistemas autónomos.</li>
</ul>
<p><a href="https://heavytechasia.com/jd-com-to-train-100-000-engineers-to-run-robots-remotely/">Ler fonte completa</a></p>

<h4>Performance Prompts</h4>
<ul>
  <li>Brendan Gregg contextualiza a transição para uma nova era de engenharia de desempenho centrada em prompts de IA, competências e agentes, sucedendo às eras da matemática de desempenho (1960-2000) e das ferramentas de performance (2000-2020).</li>
  <li>A metodologia demonstra a aplicação prática de prompts estruturados para recolha de perfis de CPU (através de profilers contínuos), gerando tabelas enumeradas de otimizações e estimativas de ganho de velocidade baseadas em métricas de sistemas.</li>
  <li>Esta mudança paradigmática importa para engenheiros e investigadores porque redefine o papel do profiling de sistemas, integrando grandes modelos de linguagem na automação da análise de estrangulamentos (<em>bottlenecks</em>) em aplicações complexas.</li>
  <li>Para estudantes de engenharia informática, ilustra como dominar a formulação de prompts técnicos e analíticos se torna numa competência complementar indispensável ao uso de ferramentas tradicionais de observabilidade (como eBPF ou perf).</li>
</ul>
<p><a href="https://www.brendangregg.com/blog//2026-12-29/performance-prompts.html">Ler fonte completa</a></p>

## Notícias Gerais & Polémicas de AI

<h3>Notícias Gerais & Polémicas de AI</h3>

<h4>2026’s biggest power play</h4>
<ul>
  <li>O novo centro de dados de IA da Meta na Luisiana previa consumir anualmente o triplo da eletricidade utilizada pela cidade de Nova Orleães, num projeto de 27 mil milhões de dólares.</li>
  <li>Para colmatar a enorme procura energética, a empresa de serviços públicos local Entergy planeou a construção de três novas centrais a gás.</li>
  <li>Este acontecimento ilustra o enorme poder e o impacto que as grandes empresas tecnológicas detêm atualmente sobre os sistemas energéticos e as redes elétricas nacionais.</li>
</ul>
<p><a href="https://www.theverge.com/report/1057753/ai-tech-data-center-influence-energy-electricity-grids">Ler fonte completa</a></p>

<h4>Google’s Gemini AI code breach is being investigated by the FBI</h4>
<ul>
  <li>O FBI está a investigar um ciberataque recente contra a Google que permitiu a piratas informáticos roubar código de dois modelos recentes de IA, nomeadamente o Gemini 4 Hydrogen e o Carbon.</li>
  <li>A Google está a colaborar ativamente com a agência federal para resolver o incidente de segurança, embora a extensão exata do que foi comprometido permaneça incerta.</li>
  <li>Esta violação de segurança expõe vulnerabilidades críticas na proteção de propriedade intelectual e arquiteturas de modelos avançados de Inteligência Artificial.</li>
</ul>
<p><a href="https://www.theverge.com/tech/1063534/google-gemini-hydrogen-carbon-ai-code-theft-fbi">Ler fonte completa</a></p>

<h4>How to get the AI pop-ups in your Google Docs to go away</h4>
<ul>
  <li>Muitos utilizadores têm enfrentado janelas e caixas de texto intrusivas com o assistente "write with Gemini" ao abrirem o Google Docs para escrever.</li>
  <li>O problema pode ser mitigado desativando a barra inferior nas preferências do Gemini no menu superior do Google Docs, ou desligando as "smart features" globais nas definições do Gmail.</li>
  <li>A polémica ilustra a frustração gerada por decisões de design de produto que forçam a integração de ferramentas de IA generativa nos fluxos de trabalho do dia a dia.</li>
</ul>
<p><a href="https://techcrunch.com/2026/12/30/how-to-turn-off-ai-in-your-google-docs/">Ler fonte completa</a></p>
