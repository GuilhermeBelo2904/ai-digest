## Investigação (CV, 3D & AI)

<h3>Investigação (CV, 3D & AI)</h3>

<h4>MM-ImpBench: Measuring Multimodal Implicitness for Graded Evaluation of Vision–Language Models</h4>
<ul>
  <li><strong>O que aconteceu:</strong> Foi introduzido o MM-ImpBench, um novo benchmark e métrica (MM-ImpScore) para avaliar a capacidade dos modelos visão-linguagem (VLMs) em reconhecer significados implícitos em pares de imagem e texto.</li>
  <li><strong>Ponto técnico:</strong> Em vez de usar rótulos binários, a implicitude multimodal é tratada como uma propriedade contínua e independente da tarefa, calculada através da discrepância entre o significado composicional de superfície e o significado pragmático conjunto.</li>
  <li><strong>Porque importa:</strong> Os testes mostram que a precisão dos detetores diminui à medida que a indirectude aumenta; esta métrica permite direcionar apenas as entradas de alta implicitude para raciocínio detalhado, mantendo a baixa latência.</li>
</ul>
<p><a href="https://arxiv.org/abs/2612.49855">Ler fonte completa</a></p>

<h4>Manina-4B-HD-2.0: Pure Native GUI Grounding with Coordinate GRPO and Foveated Refinement</h4>
<ul>
  <li><strong>O que aconteceu:</strong> Surgiu o Manina-4B-HD-2.0, um modelo nativo de 4 mil milhões de parâmetros focado em <em>grounding</em> de interfaces gráficas (GUI), construído sobre a arquitetura Qwen3.5-4B.</li>
  <li><strong>Ponto técnico:</strong> O modelo utiliza uma abordagem de cabeça única pura através de afinamento supervisionado (SFT) multi-escala, otimização de política relativa de grupo por coordenadas (Coordinate GRPO) e refinamento foveado condicionado por resolução e confiança.</li>
  <li><strong>Porque importa:</strong> Evita o uso de cabeças de leitura espacial personalizadas que quebram a compatibilidade com runtimes quantizados, oferecendo pesos otimizados em formatos nativos e GGUF para fácil implementação em edge e múltiplos dispositivos.</li>
</ul>
<p><a href="https://arxiv.org/abs/2612.49343">Ler fonte completa</a></p>

<h4>Physics Shaped by Loss: Learning and Using Physical Representations under Flow Matching and Noise Prediction</h4>
<ul>
  <li><strong>O que aconteceu:</strong> Foi realizado um estudo de interpretabilidade controlado para comparar o impacto da difusão por predição de ruído e do <em>flow matching</em> linear na aquisição e uso de representações físicas por geradores de vídeo.</li>
  <li><strong>Ponto técnico:</strong> A investigação concluiu que o <em>flow matching</em> aprende histórias de cenas mais fiéis e gera trajetórias mais precisas, identificando o alvo de predição e a ponderação da perda como fatores críticos para esta vantagem.</li>
  <li><strong>Ponto técnico avançado:</strong> Através de intervenções causais, verificou-se que os transformers beneficiam mais de melhores representações de cena, enquanto as redes U-Net aproveitam mais a aprendizagem da sua utilização eficaz.</li>
</ul>
<p><a href="https://arxiv.org/abs/2612.494943">Ler fonte completa</a></p>

<h4>Fiber-wise Wasserstein Gradient Flow Distillation for One-step Generation with Concept Unlearning</h4>
<ul>
  <li><strong>O que aconteceu:</strong> Foi proposto o DaF-Flow, um framework unificado que resolve em simultâneo a distilação para geração num único passo (<em>one-step</em>) e o apagamento de conceitos (<em>concept unlearning</em>) em modelos generativos.</li>
  <li><strong>Ponto técnico:</strong> A abordagem formula o alinhamento de distribuições condicionadas por classe entre um modelo estudante de passo único e um professor multi-passo através de fluxos de gradiente de Wasserstein com fibras (<em>fibered Wasserstein gradient flows</em>).</li>
  <li><strong>Porque importa:</strong> Permite o transporte distribucional independente por classe e o redirecionamento de classes-alvo para classes de referência sem exigir redes adicionais de pontuação ou estimativa de velocidade.</li>
</ul>
<p><a href="https://arxiv.org/abs/2612.49851">Ler fonte completa</a></p>

<h4>CellExam: Evaluating Large Language Models Across Five Single-Cell Tasks</h4>
<ul>
  <li><strong>O que aconteceu:</strong> Foi desenvolvido o CellExam, um benchmark composto por 6.803 perguntas distribuídas por cinco tarefas analíticas de células singulares, avaliando modelos de linguagem de grande escala (LLMs) face a modelos especializados.</li>
  <li><strong>Ponto técnico:</strong> O estudo revelou que os LLMs respondem principalmente com base nos nomes dos genes e em conhecimento de "livro escolar", tendo fraco desempenho quando a resposta depende estritamente do estado celular medido.</li>
  <li><strong>Porque importa:</strong> Demonstra que, embora os LLMs superem a seleção aleatória, modelos lineares tradicionais continuam a superá-los na maioria das sub-tarefas, expondo limitações críticas no uso de LLMs para genómica quantitativa.</li>
</ul>
<p><a href="https://arxiv.org/abs/2612.49864">Ler fonte completa</a></p>

<h4>XLoom: Weaving One Shared Transformer Through Encoder and Decoder for 0.1M-Parameter Crack Segmentation</h4>
<ul>
  <li><strong>O que aconteceu:</strong> Foi apresentado o XLoom, um modelo ultra-leve de segmentação de fissuras com apenas cerca de 0,1 milhões de parâmetros, direcionado para inspeção estrutural em dispositivos de <em>edge</em> com restrições de recursos.</li>
  <li><strong>Ponto técnico:</strong> O modelo partilha e reaproveita um único transformador de dois blocos através de dois estágios de codificador e descodificador, utilizando atenção de subespacio multi-cabeça encaminhada (RMSA) para reduzir drasticamente os parâmetros.</li>
  <li><strong>Porque importa:</strong> Remove 53,6% dos parâmetros com uma quebra mínima de desempenho, alcançando novos resultados de estado da arte em benchmarks como Crack500 e CrackMap sem escalar o custo computacional com o tamanho de entrada.</li>
</ul>
<p><a href="https://arxiv.org/abs/2612.49219">Ler fonte completa</a></p>

## Modelos & Pesos Abertos

<h3>Agentic Resource Discovery 1.0 e Banyan: Conectar Agentes aos Dados Abertos Globais</h3>
<ul>
  <li><strong>O que aconteceu:</strong> A Hugging Face lançou o Agentic Resource Discovery (ARD) 1.0 e o Open Knowledge Format (OKF), juntamente com o serviço de descoberta Banyan, permitindo que agentes de IA procurem e utilizem dados abertos de forma padronizada.</li>
  <li><strong>Como funciona / Ponto técnico:</strong> O Banyan cobre mais de 125.000 variáveis públicas de entidades como o Banco Mundial, SEC, Eurostat e US Census, utilizando o protocolo ARD para descrever fontes de dados em OKF sem copiar as tabelas subjacentes, permitindo que os agentes obtenham números em direto através de clientes MCP.</li>
  <li><strong>Porque importa:</strong> Resolve o problema de sobrecarga de contexto e rigidez de configurações estáticas, permitindo que modelos (incluindo modelos mais pequenos) procurem e acedam dinamicamente a fontes de dados públicas e privadas em runtime de forma eficiente.</li>
</ul>
<p><a href="https://huggingface.co/blog/agentic-resource-discovery">Ler fonte completa</a></p>

## Engenharia, Frameworks & Inferência

<h3>Engenharia, Frameworks & Inferência</h3>

<h4>Impossibilidade de alteração de email em contas Anthropic gera polémica e debate sobre o RGPD</h4>
<ul>
  <li>Utilizadores de planos pessoais da Anthropic, incluindo subscritores do Claude, descobriram que não é possível alterar o endereço de email associado à conta por limitações de conceção da plataforma.</li>
  <li>A única alternativa recomendada pelo chatbot de suporte passa por exportar os dados, cancelar a subscrição, apagar a conta e criar uma nova, o que foi amplamente criticado como uma prática hostil para o utilizador.</li>
  <li>Especialistas e membros da comunidade lembraram que, sob jurisdições com leis de privacidade rigorosas como a União Europeia, o Regulamento Geral sobre a Proteção de Dados (Artigo 16.º) obriga as empresas a retificar dados pessoais mediante pedido, prevalecendo sobre as políticas internas das plataformas.</li>
</ul>
<p><a href="https://news.ycombinator.com/item?id=51145835">Ler fonte completa</a></p>

<h4>Subdomínios automáticos em localhost simplificam o desenvolvimento web local</h4>
<ul>
  <li>O domínio local <code>localhost</code> suporta subdomínios automáticos (como <code>qualquercoisa.localhost</code> ou estruturas aninhadas) que resolvem diretamente para o endereço de loopback <code>127.0.0.1</code>.</li>
  <li>Esta funcionalidade nativa elimina a necessidade de configurar manualmente o ficheiro <code>/etc/hosts</code> para gerar múltiplos domínios de teste.</li>
  <li>Para além de poupar tempo de configuração em aplicações web complexas, os navegadores modernos tratam estes domínios como seguros por predefinição, permitindo testar fluxos HTTP/HTTPS locais sem certificados SSL manuais.</li>
</ul>
<p><a href="https://news.ycombinator.com/item?id=51146184">Ler fonte completa</a></p>

<h4>Codex Desktop apanha comunidade de surpresa ao enviar diffs de Git com telemetria desativada</h4>
<ul>
  <li>Foi reportada uma falha crítica no repositório oficial do Codex da OpenAI (Issue #71902) em que a aplicação desktop envia diffs de Git em bruto para os servidores de telemetria, mesmo com as opções de recolha de dados analíticos explicitamente desativadas.</li>
  <li>O principal ponto técnico e de segurança alarmante reside no facto de estes diffs incluírem conteúdo com padrões semelhantes a credenciais, tokens de acesso e segredos de desenvolvimento.</li>
  <li>O incidente levanta sérias questões sobre o comportamento de ferramentas de IA baseadas em ambiente de trabalho e a fiabilidade dos interruptores de privacidade ("opt-out") em software proprietário de programação assistida.</li>
</ul>
<p><a href="https://github.com/openai/codex/issues/71902">Ler fonte completa</a></p>

<h4>The Last Shelf: Um projeto descentralizado para preservação de literatura digital</h4>
<ul>
  <li>Lançado de forma independente, o projeto <i>The Last Shelf</i> utiliza metadados e listas de torrents públicas de bibliotecas sombra (como Anna's Archive ou LibGen) para criar um catálogo descentralizado de livros e artigos académicos.</li>
  <li>A aplicação funciona com base na rede BitTorrent, permitindo que os utilizadores mantenham cópias locais parciais de obras literárias e científicas em risco de desaparecer, agindo como guardiões de conteúdos raros.</li>
  <li>A arquitetura descentralizada importa porque mitiga o ponto único de falha associado à apreensão de domínios ou encerramento de servidores centrais, garantindo a resiliência a longo prazo da preservação digital através de partilha ponto a ponto.</li>
</ul>
<p><a href="https://thelastshelf.org/">Ler fonte completa</a></p>

## Notícias Gerais & Polémicas de AI

<h3>Notícias Gerais & Polémicas de AI</h3>

<h4>The AI graveyard: a running list of projects and startups that didn’t make it</h4>
<ul>
  <li>O artigo documenta o encerramento e as dificuldades financeiras de várias startups e projetos de inteligência artificial de destaque, incluindo a falência da plataforma de chat Character.ai e o fecho de aplicações como a Mem e a Rocket.</li>
  <li>Segundo um relatório da S&P Global Market Intelligence de 2025, 42% das empresas abandonam as suas iniciativas de IA antes de chegarem à fase de produção, devido a desafios técnicos, dificuldades de escala, falta de financiamento ou fraca procura.</li>
  <li>Para um estudante de engenharia, estes dados servem como um estudo de caso crítico sobre a viabilidade comercial e os obstáculos operacionais reais na implementação de sistemas inteligentes no mercado.</li>
</ul>
<p><a href="https://techcrunch.com/2026/12/31/the-ai-graveyard-a-running-list-of-projects-and-startups-that-didnt-make-it/">Ler fonte completa</a></p>

<h4>Meet the new tech laws of 2027</h4>
<ul>
  <li>Novas legislações tecnológicas entraram em vigor em vários estados, impondo restrições e novas regras para mitigar riscos associados à saúde mental online, custos energéticos e conteúdos gerados por IA.</li>
  <li>As leis introduzem exigências regulatórias diretas, como o banimento de feeds algorítmicos para menores e a obrigação de maior transparência técnica por parte das empresas que desenvolvem modelos de IA de fronteira.</li>
  <li>Este panorama legislativo é fundamental para engenheiros e investigadores entenderem o enquadramento legal e as restrições de conformidade que condicionam o desenvolvimento de algoritmos e sistemas de visão por computador.</li>
</ul>
<p><a href="https://www.theverge.com/policy/1062472/state-tech-ai-laws-2027/">Ler fonte completa</a></p>

<h4>AI is coming up with math that even experts find strange</h4>
<ul>
  <li>Agentes de IA da OpenAI e da Anthropic foram utilizados para explorar problemas complexos de matemática e ciência da computação, resultando em abordagens inovadoras como a chamada “tensor geometry” aplicada a desafios teóricos.</li>
  <li>Os sistemas desenvolveram métodos e teorias matemáticas que especialistas humanos de topo, como matemáticos de Oxford, consideram totalmente invulgares e difíceis de compreender na íntegra.</li>
  <li>O avanço demonstra que os modelos estão a ir além da mera memorização, gerando raciocínios originais que abrem novos caminhos na investigação computacional e na resolução de problemas formais complexos.</li>
</ul>
<p><a href="https://techcrunch.com/2026/12/31/ai-is-coming-up-with-math-that-even-experts-find-strange/">Ler fonte completa</a></p>
