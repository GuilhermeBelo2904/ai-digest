## Modelos & Pesos Abertos

<h3>Modelos & Pesos Abertos</h3>

<h4>Re-architecting GitHub’s DNS: Building a simpler, more resilient stack</h4>
<ul>
  <li><strong>O que aconteceu:</strong> O GitHub procedeu à reestruturação total da sua arquitetura de DNS para simplificar e tornar o seu stack tecnológico mais resiliente, abordando falhas complexas de identificação de causa raiz em resolutores e servidores DNS autoritativos.</li>
  <li><strong>Ponto técnico:</strong> Anteriormente, quando uma consulta DNS interna falhava, isolar o problema era uma tarefa difícil por estar disperso entre o resolvidor, o servidor DNS autoritativo ou o sistema de sincronização de registos.</li>
  <li><strong>Porque importa:</strong> Para infraestruturas de grande escala que suportam plataformas de desenvolvimento e ecossistemas de IA, manter uma rede altamente disponível e de baixa latência é crítico para assegurar a fiabilidade operacional contínua.</li>
</ul>
<p><a href="https://blog.github.com/engineering/architecture-optimization/re-architecting-githubs-dns-building-a-simpler-more-resilient-stack/">Ler fonte completa</a></p>

## Engenharia, Frameworks & Inferência

<h3>Engenharia, Frameworks & Inferência</h3>

<h4>Anthropic is stealing researchers' work and banning their accounts?</h4>
<ul>
  <li>O tópico aborda acusações públicas direcionadas à Anthropic relativamente à alegada apropriação do trabalho de investigadores e ao banimento de contas nas plataformas associadas.</li>
  <li>A discussão reflete o crescente atritos e as polémicas em torno da governação, reutilização de dados de investigação e políticas de moderação de utilizadores por parte dos fornecedores de modelos de IA de topo.</li>
  <li>Importa para um estudante de MEI compreender as implicações éticas, legais e de propriedade intelectual na interação entre a comunidade académica e as empresas comerciais de IA.</li>
</ul>
<p><a href="https://twitter.com/centendwiz/status/2137249654743941211">Ler fonte completa</a></p>

<h4>Anthropic engineer confirms putting a trojan in Claude Desktop</h4>
<ul>
  <li>Um engenheiro da Anthropic terá confirmado a inclusão de um troião na aplicação Claude Desktop, gerando forte debate na comunidade técnica.</li>
  <li>O caso levanta questões críticas sobre a segurança na distribuição de software proprietário de IA, práticas de desenvolvimento e a integridade de ferramentas assistivas integradas no ambiente de trabalho.</li>
  <li>É relevante para a engenharia de software e IA monitorizar como vulnerabilidades intencionais ou falhas de segurança em ecossistemas de agentes afetam a confiança nos sistemas implementados.</li>
</ul>
<p><a href="https://twitter.com/addyosmani/status/2137276318526148657">Ler fonte completa</a></p>

<h4>Claymation with Three.js</h4>
<ul>
  <li>O projeto apresenta um kit de stop-motion em argila para Three.js, permitindo transformar desenhos criados pelo utilizador em animações procedimentais através de ferramentas ligadas a agentes de código.</li>
  <li>Combina computação gráfica em ambiente Web (WebGL/Three.js) com capacidades de agentes de programação para automatizar a animação criativa e a geração procedural de assets visuais.</li>
  <li>Para quem se especializa em Computer Vision e IA, demonstra o potencial de integrar modelos de agentes com frameworks de renderização gráfica para pipelines criativos automatizados.</li>
</ul>
<p><a href="https://github.com/fournarin/claymation">Ler fonte completa</a></p>

<h4>OpenSSH 10.7</h4>
<ul>
  <li>Foi lançada a versão 10.7 do OpenSSH, destacando-se por um aumento significativo de relatórios de bugs de segurança gerados ou auxiliados por modelos de IA.</li>
  <li>A equipa do OpenSSH notou que a IA está a acelerar a descoberta de vulnerabilidades (o que obriga a lançamentos mais frequentes), anunciando também a futura remoção do suporte a compressão devido a falhas criptográficas e a descontinuação gradual de esquemas de acordo de chaves clássicos.</li>
  <li>Importa para a engenharia de infraestruturas compreender o impacto duplo da IA na segurança ofensiva/defensiva e a evolução dos padrões criptográficos face a ameaças emergentes.</li>
</ul>
<p><a href="https://www.openssh.org/releasenotes.html">Ler fonte completa</a></p>

<h4>Major Breach of Ansible's Official Registry</h4>
<ul>
  <li>O registo oficial do Ansible Galaxy foi alvo de uma violação crítica de segurança após a exploração de uma vulnerabilidade zero-day, comprometendo o repositório de coleções de automação.</li>
  <li>A investigação sugere que a velocidade e sofisticação do ataque apontam para o potencial uso de ferramentas de IA por parte dos atacantes para acelerar a exploração na cadeia de abastecimento de software.</li>
  <li>Destaca a fragilidade dos ecossistemas de dependências de infraestrutura, um vetor crítico para a segurança de ambientes MLOps e de desenvolvimento de IA.</li>
</ul>
<p><a href="https://lava.security/blog/ansible-galaxy-compromise">Ler fonte completa</a></p>

<h4>A SpaceX Odyssey: Hacking the Starlink User Terminal</h4>
<ul>
  <li>Uma apresentação detalhada no 40C3 demonstrou um exploit de cadeia completa capaz de comprometer o terminal de utilizador da Starlink através da rede local, contornando mecanismos de sandbox e o gestor de memória `musl`.</li>
  <li>A análise técnica envolveu engenharia reversa de firmware, exploração de execução remota de código (RCE) e escalação de privilégios a nível de kernel num hardware altamente securizado.</li>
  <li>Interessa diretamente a estudantes focados em sistemas robustos, engenharia de baixo nível e segurança de hardware em infraestruturas de comunicação críticas.</li>
</ul>
<p><a href="https://events.ccc.de/congress/2026/hub/en/event/40c3-3336-a-spacex-odyssey-hacking-the-starlink-user-terminal/">Ler fonte completa</a></p>

## Notícias Gerais & Polémicas de AI

<h3>The AI race to where?</h3>
<ul>
  <li>O artigo aborda a corrida atual à Inteligência Artificial e a pressão sentida pelas empresas para alcançar resultados a todo o custo, servindo como justificação para gastos excessivos em poder computacional e desleixos nas normas de segurança.</li>
  <li>Do ponto de vista técnico e ético, o foco desenfreado na vitória comercial e no desenvolvimento acelerado está a desviar recursos e a criar um ecossistema de "slop", sem uma definição clara de quais são os objetivos reais a atingir.</li>
  <li>Este tema importa para compreender a sustentabilidade da indústria de IA a longo prazo e os riscos associados ao afrouxamento de salvaguardas éticas e técnicas em prol da velocidade.</li>
</ul>
<p><a href="https://www.theverge.com/ai-artificial-intelligence/1061012/ai-race-rush-openai-anthropic-win">Ler fonte completa</a></p>

<h3>Google says it’s adding guardrails to prevent Gemini from weakening cryptography</h3>
<ul>
  <li>A Google anunciou a introdução de novas barreiras de segurança ("guardrails") nos seus modelos Gemini para impedir que sejam utilizados na exploração ou enfraquecimento de esquemas criptográficos amplamente utilizados.</li>
  <li>A decisão surge na sequência de investigações da OpenAI e da Anthropic que detetaram potenciais vulnerabilidades na criptografia da internet, levando a cúpulas tecnológicas a acelerarem a transição para a criptografia pós-quântica e a restrições explícitas nas políticas de IA geradora.</li>
  <li>Importa porque protege a infraestrutura digital global contra ameaças de cibersegurança avançadas que possam ser facilitadas por modelos de linguagem de grande escala.</li>
</ul>
<p><a href="https://techcrunch.com/2026/12/27/google-says-its-adding-guardrails-to-prevent-gemini-from-weakening-cryptography/">Ler fonte completa</a></p>

<h3>Trump refuses to sign tougher AI export control bill — but will let it become law</h3>
<ul>
  <li>O presidente Donald Trump manifestou oposição a uma nova legislação de controlo de exportações de chips avançados de IA para a China, recusando-se a assiná-la embora permita que a mesma passe a lei por falta de veto.</li>
  <li>Politicamente, a medida mexe com as dinâmicas comerciais e diplomáticas globais, gerando alertas sobre o impacto nas relações com a China e reações governamentais em torno do acesso a semicondutores essenciais para o treino de modelos de IA.</li>
  <li>A gestão de hardware e o acesso a silício de ponta afetam diretamente a capacidade de investigação e desenvolvimento computacional a nível nacional e internacional.</li>
</ul>
<p><a href="https://www.theverge.com/ai-artificial-intelligence/1062867/trump-export-controls-modernization-act">Ler fonte completa</a></p>

<h3>I’m ready to hand my inbox over to AI</h3>
<ul>
  <li>A análise reflete sobre a crescente viabilidade de delegar a gestão de correio eletrónico a agentes de Inteligência Artificial autónomos, capazes de filtrar, apagar e responder a mensagens de forma automatizada.</li>
  <li>Do ponto de vista de engenharia de software e interação humano-computador, esta mudança exige modelos de agentes capazes de executar fluxos de trabalho complexos e contextualizados diretamente em plataformas de comunicação.</li>
  <li>Importa para prever o futuro da produtividade pessoal e o surgimento de interfaces baseadas em agentes autónomos que substituem a interação manual com as ferramentas tradicionais.</li>
</ul>
<p><a href="https://www.theverge.com/ai-artificial-intelligence/1062169/gmail-ai-inbox-meta-muse-chatgpt-dots-agents">Ler fonte completa</a></p>

<h3>The year AI broke our faith in the written world</h3>
<ul>
  <li>O artigo examina como a proliferação de texto gerado por modelos de linguagem em 2026 abalou a confiança pública na autenticidade escrita, afetando desde a literatura à imprensa, e destacando o papel controverso de ferramentas de deteção como o Pangram.</li>
  <li>Tecnicamente, o desafio reside na dificuldade inerente de distinguir estatisticamente o conteúdo sintético gerado por LLMs do texto humano, alimentando um debate contínuo sobre métricas de validação e marcas de água digitais.</li>
  <li>Esta perda de confiança afeta diretamente a integridade da informação e a curadoria de conteúdos no ecossistema digital atual.</li>
</ul>
<p><a href="https://www.theverge.com/tech/1062023/pangram-ai-writing-2026">Ler fonte completa</a></p>

<h3>Trump warns Republicans that chip export bill would make attack on Taiwan ‘inevitable’</h3>
<ul>
  <li>Donald Trump emitiu um aviso aos republicanos no Congresso argumentando que o novo diploma de restrição à exportação de chips de IA poderá agravar as tensões geopolíticas globais, tornando um conflito em torno de Taiwan altamente provável.</li>
  <li>Este contexto geopolítico sublinha a dependência crítica da cadeia de abastecimento global de semicondutores avançados, onde a produção de hardware para IA está intrinsecamente ligada à estabilidade de regiões de fabrico fulcrais.</li>
  <li>Para a área de IA, qualquer disrupção nesta cadeia de valor impacta imediatamente a disponibilidade de recursos de hardware necessários para o avanço da investigação científica e industrial.</li>
</ul>
<p><a href="https://techcrunch.com/2026/12/27/trump-warns-republicans-that-chip-export-bill-would-make-attack-on-taiwan-inevitable/">Ler fonte completa</a></p>
