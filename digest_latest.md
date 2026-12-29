## Investigação (CV, 3D & AI)

<h3>Investigação (CV, 3D & AI)</h3>

<h4>Generating PCG from ECG Using a Diffusion Transformer Trained via Latent Flow Matching</h4>
<ul>
  <li><strong>O que aconteceu:</strong> Foi proposta uma arquitetura geradora para sintetizar formas de onda de fonocardiografia (PCG) condicionadas a sinais de eletrocardiografia (ECG), combatendo a escassez de dados multimodais sincronizados de alta fidelidade.</li>
  <li><strong>Como funciona:</strong> A estrutura combina um codificador convolucional determinista para incorporar o ECG, um codificador autoencoder variacional (VAE) para comprimir o PCG num espaço latente temporal, e um transformador de difusão (DiT) para modelar o campo de velocidade através de "rectified flow matching" (RFM).</li>
  <li><strong>Porque importa:</strong> Embora supere os resultados anteriores de LSTM em coerência espectral e correlação, os valores absolutos continuam modestos, exigindo validação adicional em tarefas a jusante para provar a sua utilidade clínica.</li>
</ul>
<p><a href="https://arxiv.org/abs/2612.41938">Ler fonte completa</a></p>

<h4>Materialist: From Baked Appearance to Editable 3D Assets</h4>
<ul>
  <li><strong>O que aconteceu:</strong> Foi desenvolvido o Materialist, um fluxo de trabalho baseado em agentes para converter malhas 3D com texturas estáticas (baked appearance) em ativos tridimensionais totalmente editáveis.</li>
  <li><strong>Como funciona:</strong> O sistema delega a segmentação e a geometria multivista para ferramentas especializadas, enquanto recorre a um modelo de visão-linguagem (VLM) para decisões semânticas, utilizando o SAM 3.1 fine-tuned com uma cabeça de competição densa para decodificar prompts de texto e pontos numa única vista.</li>
  <li><strong>Porque importa:</strong> Permite ultrapassar a rigidez dos geradores 3D nativos ao separar componentes de superfície para edição local, alcançando um mIoU superior face a baselines de segmentação 3D e reduzindo drasticamente o tempo e tokens computacionais.</li>
</ul>
<p><a href="https://arxiv.org/abs/2612.41872">Ler fonte completa</a></p>

<h4>Visual Vital Neurons: A Sparse Neuron Set Maintains Visual Viability in Large Vision-Language Models</h4>
<ul>
  <li><strong>O que aconteceu:</strong> Investigadores identificaram os "Visual Vital Neurons" (VVNs), um conjunto extremamente esparso e consistente entre tarefas de neurónios no codificador visual de Modelos de Visão-Linguagem de Grande Escala (LVLMs).</li>
  <li><strong>Como funciona:</strong> Através de intervenções causais ao nível dos neurónios com imagens de teste, verificou-se que a supressão dos VVNs induz uma "afasia visual", fazendo o desempenho descer para níveis equivalentes ao uso de imagens em branco, sem afetar o comportamento básico de geração textual.</li>
  <li><strong>Porque importa:</strong> Demonstra que estes neurónios formam um mecanismo calibrado para manter a evidência visual online, motivando a quantização consciente de VVNs para melhorar a precisão em baixos bits com sobrecarga de memória negligenciável.</li>
</ul>
<p><a href="https://arxiv.org/abs/2612.41491">Ler fonte completa</a></p>

<h4>Compact Ordinal Interfaces for Monotone-Invariant Cross-Domain Transfer in Chest X-Ray Vision-Language Models</h4>
<ul>
  <li><strong>O que aconteceu:</strong> Foi criado o Monotone-Order Structural Sketch (MOSS), uma interface de canalização ordinal compacta para melhorar a análise de radiografias de tórax com VLMs médicos congelados face a variações de aquisição institucional.</li>
  <li><strong>Como funciona:</strong> O MOSS comprime representações densas de transformação binária através de amostragem espacial esparsa, estatísticas direcionais, coeficientes de projeção ordinal quadrática e canais de comparação fina, preservando a invariância matemática sob remapeamentos estritamente crescentes.</li>
  <li><strong>Princípio técnico:</strong> A abordagem reduz o número de parâmetros da primeira camada e operações MAC em cerca de 8,96× e a pegada de memória GPU em relação a métodos anteriores, mantendo a transferência zero-shot em benchmarks externos.</li>
</ul>
<p><a href="https://arxiv.org/abs/2612.41550">Ler fonte completa</a></p>

<h4>MemLoop: Agentic Long-Video Understanding with Active Multimodal Memory</h4>
<ul>
  <li><strong>O que aconteceu:</strong> Foi introduzido o MemLoop, uma estrutura baseada em agentes concebida para melhorar a compreensão de vídeos longos através do uso de memória multimodal ativa.</li>
  <li><strong>Como funciona:</strong> O framework executa um ciclo de duas voltas iterativo: numa fase amostragem de fotogramas relevantes para a questão e, na outra, grava a evidência visual numa memória externa persistente, limpando os fotogramas temporários para controlar o crescimento do contexto.</li>
  <li><strong>Porque importa:</strong> Ultrapassa as limitações dos modelos que convertem vídeos em texto ou sofrem com limites de contexto estritos, superando o estado da arte em múltiplos benchmarks de vídeo longo com ganhos expressivos de desempenho.</li>
</ul>
<p><a href="https://arxiv.org/abs/2612.41569">Ler fonte completa</a></p>

<h4>Understanding Visual Representations for Attribute Alignment</h4>
<ul>
  <li><strong>O que aconteceu:</strong> Foi proposto o Shared-Private Intermedia (SP-INTER), um framework para compreender e modelar a forma como atributos visuais modificam as características dos patches de um codificador visual congelado.</li>
  <li><strong>Como funciona:</strong> Operadores sequenciais não lineares aprendem simultaneamente um código para editar e outro para manter fixo como contexto, adicionando a alteração prevista de volta às características originais para atualizar a perspetiva do objeto.</li>
  <li><strong>Porque importa:</strong> Permite prever o efeito de alterações combinadas (como rotação e translação) em objetos nunca antes vistos e melhora significativamente a interseção sobre união (IoU) de máscaras em tarefas de segmentação baseadas em atributos.</li>
</ul>
<p><a href="https://arxiv.org/abs/2612.41613">Ler fonte completa</a></p>

## Engenharia, Frameworks & Inferência

<h3>Engenharia, Frameworks & Inferência</h3>

<h4>Anthropic remove funcionalidade do Claude que fazia varredura silenciosa de dispositivos</h4>
<ul>
  <li>A Anthropic removeu o módulo não documentado denominado “Umber Finch”, que recolhia de forma silenciosa informações sobre os computadores dos utilizadores sem aviso prévio claro.</li>
  <li>O ponto técnico e polémico reside na falta de transparência e na intrusão de software de IA a operar em background, recolhendo dados de hardware e sistema sem o consentimento explícito do utilizador.</li>
  <li>A questão é relevante para a engenharia de sistemas e privacidade, pois demonstra os riscos de telemetria opaca em ferramentas de IA e a necessidade de auditar o comportamento de agentes e frameworks no end-user.</li>
</ul>
<p><a href="https://www.theverge.com/ai-artificial-intelligence/1063167/anthropic-claude-umber-finch-module-device-scanner">Ler fonte completa</a></p>

<h4>Google relata exfiltração não autorizada de código dos modelos Gemini 4 Hydrogen e Carbon</h4>
<ul>
  <li>A Google reportou que um atacante conseguiu copiar código proprietário associado aos seus modelos Gemini 4 Hydrogen e Carbon a partir de um ambiente de testes.</li>
  <li>O incidente destaca vulnerabilidades críticas em pipelines de desenvolvimento de IA e nos mecanismos de isolamento de ambientes de teste (<em>testing environments</em>) para artefactos de modelos de grande escala.</li>
  <li>Importa para a cibersegurança em AI e gestão de infraestruturas, evidenciando o valor estratégico e o risco de espionagem industrial em torno de pesos e arquiteturas de modelos de nova geração.</li>
</ul>
<p><a href="https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/">Ler fonte completa</a></p>

<h4>Sony atualiza política de privacidade da PlayStation com regras de IA sem opção de exclusão</h4>
<ul>
  <li>A Sony atualizou a sua política de privacidade global para permitir explicitamente a utilização de dados pessoais de jogadores no treino de modelos de inteligência artificial e machine learning, sem disponibilizar uma opção de exclusão (<em>opt-out</em>).</li>
  <li>A polémica foca-se na introdução retroativa de cláusulas contratuais de recolha de dados de utilização para fins de treino comercial, com prazos de notificação dilatados aos utilizadores.</li>
  <li>É relevante para a engenharia de dados e conformidade regulamentar, sublinhando os desafios éticos e legais na recolha massiva de dados de interações para otimização e treino de modelos.</li>
</ul>
<p><a href="https://www.notebookcheck.net/New-PlayStation-Privacy-Policy-lets-Sony-train-AI-on-personal-data-with-no-opt-out.1488073.0.html">Ler fonte completa</a></p>

<h4>Provas formais em Lean para a Conjetura de Langlands e Riemann</h4>
<ul>
  <li>Foram publicadas no GitHub submissões de provas formais automatizadas em Lean cobrindo marcos matemáticos complexos, como a Reciprocidade de Langlands e a Hipótese de Riemann generalizada.</li>
  <li>O funcionamento baseia-se na verificação formal de teoremas através de assistentes de prova (<em>proof assistants</em>), onde o código em Lean valida rigorosamente cada passo dedutivo sem depender da intuição humana.</li>
  <li>Importa para a interseção entre computação, IA e matemática formal, abrindo caminho para a verificação automatizada de algoritmos matemáticos avançados e o uso de LLMs na geração de provas verificáveis.</li>
</ul>
<p><a href="https://github.com/constantterm/gln/tree/main">Ler fonte completa</a></p>

<h4>Kanti TTS: Modelo Neural de Síntese de Voz de 254KB focado em CPU para Microcontroladores</h4>
<ul>
  <li>Foi lançado o Kanti TTS, um modelo de conversão de texto em voz (<em>Text-to-Speech</em>) de código aberto que ocupa apenas 254 KB e corre inteiramente em microcontroladores baseados em CPU (como o ESP32-C3).</li>
  <li>Tecnicamente, o motor e a voz estão escritos em C99 puro, compilados para WebAssembly ou executados diretamente em <em>edge devices</em> de baixo consumo, sacrificando o poder de computação em nuvem pela inferência local em tempo real.</li>
  <li>É altamente relevante para computer vision e sistemas embebidos (<em>edge AI</em>), provando que arquiteturas leves conseguem executar modelos neurais eficientes com restrições severas de recursos de hardware.</li>
  <li><a href="https://kantiai.com/">Ler fonte completa</a></li>
</ul>

## Notícias Gerais & Polémicas de AI

<h3>Notícias Gerais & Polémicas de AI</h3>

<h4>When OpenAI ships your roadmap: 5 lessons for AI founders in 2027</h4>
<ul>
  <li><strong>O que aconteceu:</strong> Líderes de fundos de capital de risco e executivos tecnológicos partilharam cinco lições fundamentais para fundadores de startups de IA sobreviverem em 2027, numa altura em que gigantes como a OpenAI e a Anthropic expandem os seus produtos diretamente para o topo das aplicações criadas por terceiros.</li>
  <li><strong>Ponto técnico e estratégico:</strong> O debate aborda a defensibilidade de uma startup perante a ameaça dos grandes laboratórios de modelos de fundação, demonstrando que empresas em áreas altamente concorridas — como ferramentas de programação (por exemplo, Cursor, Cognition e Factory) — conseguiram prosperar apesar de competirem no terreno prioritário da OpenAI e da Anthropic.</li>
  <li><strong>Porque importa para a tua formação:</strong> Como estudante de MEI especializado em IA, este ecossistema mostra que a inovação ao nível da aplicação e a engenharia de software especializada continuam a ser altamente viáveis e competitivas, exigindo uma compreensão clara de como coexistir ou diferenciar-se dos modelos de grande escala.</li>
</ul>
<p><a href="https://techcrunch.com/2026/12/28/when-openai-ships-your-roadmap-5-lessons-for-ai-founders-in-2027/">Ler fonte completa</a></p>

<h4>A guide to Congress’ big plans for Big Tech</h4>
<ul>
  <li><strong>O que aconteceu:</strong> Com o início de um novo ano, o Congresso norte-americano prepara-se para colocar em prática planos concretos de regulação e responsabilização para as gigantes tecnológicas, impulsionados pelo debate em torno do impacto da IA.</li>
  <li><strong>Ponto técnico e polémico:</strong> As discussões legislativas centram-se em problemáticas cruciais associadas à infraestrutura tecnológica atual, nomeadamente o enorme consumo energético e a pressão exercida pelos centros de dados de inteligência artificial sobre as tarifas de eletricidade e redes locais.</li>
  <li><strong>Porque importa para a tua formação:</strong> A futura regulamentação da IA ditará restrições arquiteturais, padrões de conformidade e limites operacionais para o desenvolvimento de modelos e infraestruturas, fatores que qualquer engenheiro de IA deve antecipar no desenho de sistemas computacionais de grande escala.</li>
</ul>
<p><a href="https://www.theverge.com/policy/1062287/democrats-congress-tech-policy-ai-data-centers">Ler fonte completa</a></p>

<h4>Anthropic removes Claude feature that silently scanned your devices</h4>
<ul>
  <li><strong>O que aconteceu:</strong> A Anthropic removeu o módulo não documentado "Umber Finch" da aplicação Claude Desktop, após fortes reações da comunidade que classificaram a funcionalidade como software de espionagem devido à recolha silenciosa de dados dos utilizadores.</li>
  <li><strong>Ponto técnico e de privacidade:</strong> Descoberto por um programador externo, o módulo executava de forma oculta 153 queries nativas ao sistema operativo para inspecionar e recolher informações detalhadas sobre os computadores pessoais sem consentimento explícito prévio.</li>
  <li><strong>Porque importa para a tua formação:</strong> Esta polémica sublinha os riscos éticos e de segurança associados ao design de software integrado com IA (como aplicações de ambiente de trabalho), reforçando a necessidade de transparência em engenharia de sistemas e respeito rigoroso pela privacidade do utilizador final.</li>
</ul>
<p><a href="https://www.theverge.com/ai-artificial-intelligence/1063167/anthropic-claude-umber-finch-module-device-scanner">Ler fonte completa</a></p>

<h4>PlayStation has been training AI on your personal data for months</h4>
<ul>
  <li><strong>O que aconteceu:</strong> A Sony atualizou silenciosamente a sua política de privacidade para permitir a utilização de dados pessoais recolhidos automaticamente de contas PlayStation no treino de sistemas de IA, sem facultar aos jogadores uma forma clara de exclusão (<em>opt-out</em>).</li>
  <li><strong>Ponto técnico e polémico:</strong> A alteração contratual, que entrou em vigor meses antes de ser amplamente comunicada aos utilizadores, ilustra a prática generalizada da indústria em utilizar dados de telemetria e atividade de utilizadores para alimentar pipelines de treino de modelos.</li>
  <li><strong>Porque importa para a tua formação:</strong> Em IA e Ciência de Dados, a proveniência dos dados (<em>data provenance</em>) e a recolha ética são temas centrais; este caso demonstra as crescentes tensões legais e éticas na aquisição de grandes conjuntos de dados para otimização de modelos.</li>
</ul>
<p><a href="https://www.theverge.com/games/1063188/sony-playstation-policy-update-ai-training">Ler fonte completa</a></p>

<h4>Claude’s office suite is a logical step toward workplace slopification</h4>
<ul>
  <li><strong>O que aconteceu:</strong> A Anthropic lançou o seu próprio conjunto de ferramentas de escritório associado ao Claude, permitindo criar documentos e apresentações partilháveis diretamente a partir do assistente de IA.</li>
  <li><strong>Ponto técnico e de produtividade:</strong> Esta integração representa a transição natural de assistentes conversacionais isolados para ambientes de trabalho corporativos completos, embora levante questões sobre a proliferação de conteúdos automatizados de menor qualidade gerados em massa no local de trabalho.</li>
  <li><strong>Porque importa para a tua formação:</strong> Compreender a evolução das interfaces de utilizador baseadas em LLMs e ferramentas de produtividade integradas é crucial para engenheiros que desenvolvem soluções focadas na otimização de fluxos de trabalho empresariais.</li>
  <p><a href="https://www.theverge.com/ai-artificial-intelligence/1058674/claude-docs-slides-office-suite-ai-slop">Ler fonte completa</a></p>
</ul>

<h4>AI’s gift to workers in 2027 could be more security holes to patch</h4>
<ul>
  <li><strong>O que aconteceu:</strong> Estudos recentes da MIT e da Microsoft revelam que a adoção de ferramentas de IA nas empresas reduziu a contratação de programadores juniores, enquanto o volume global de vulnerabilidades de software registou um crescimento massivo.</li>
  <li><strong>Ponto técnico e de mercado:</strong> Dados de bases de vulnerabilidades federais e de investigação de IA mostram que a expansão do código gerado e a complexidade dos sistemas automatizados estão a impulsionar exponencialmente o número de falhas de segurança registadas, aumentando a procura por especialistas em cibersegurança.</li>
  <li><strong>Porque importa para a tua formação:</strong> Para um estudante especializado em AI, este cenário demonstra que o impacto da IA vai muito além da substituição de tarefas: exige um foco redobrado em engenharia de software segura, auditoria de código gerado por modelos e mitigação de vulnerabilidades sistémicas.</li>
  <p><a href="https://techcrunch.com/2026/12/28/ais-gift-to-workers-in-2027-could-be-more-security-holes-to-patch/">Ler fonte completa</a></p>
</ul>
