# -*- coding: utf-8 -*-
"""CH2: AI认知基础——从历史到前沿"""

CH2 = """
<!-- ═══════════════════════ CH2 ═══════════════════════ -->
<div class="full-bg">
<div class="inner">
<section id="ch2" style="max-width:100%;padding:4rem 0">
  <div class="ch-label">Chapter 02</div>
  <h2 class="ch-title">AI认知基础：从历史到前沿</h2>
  <p class="ch-sub">从1956年达特茅斯会议到2025年大模型时代——理解AI的来龙去脉，是做出正确管理决策的前提</p>
  <div class="divider"></div>

  <!-- 2.1 -->
  <div class="section-title">2.1 AI的发展历程：六十年的起伏</div>

  <p style="margin-bottom:1rem">人工智能的发展并非一帆风顺，而是经历了三次浪潮和两次"AI寒冬"。理解这段历史对管理者而言至关重要——它揭示了AI技术的内在规律：<strong>每次突破都需要算力、数据和算法三者同时到位</strong>。</p>

  <div class="timeline">
    <div class="tl-item">
      <div class="tl-phase">第一次浪潮 &middot; 1956-1980s</div>
      <h3>符号主义与专家系统时代</h3>
      <p><strong>核心思想：</strong>将人类知识编码为逻辑规则，让机器模拟人类推理过程。</p>
      <ul>
        <li><strong>1956年</strong> 达特茅斯会议："人工智能"一词首次提出，McCarthy、Minsky等奠基人聚首</li>
        <li><strong>1966年</strong> ELIZA：MIT Joseph Weizenbaum开发的首个对话程序，模拟心理治疗师——可视为ChatGPT的"远古祖先"</li>
        <li><strong>1974年</strong> MYCIN：斯坦福大学开发的医疗专家系统，用约600条规则诊断血液感染，准确率一度超过部分医生</li>
        <li><strong>1980年代</strong> 专家系统热潮：日本"第五代计算机"计划投入巨资，但因知识获取瓶颈和算力限制，终以"AI寒冬"收场</li>
      </ul>
      <p style="margin-top:.5rem"><strong>对医疗的影响：</strong>MYCIN证明了"AI辅助临床决策"的可能性，但手动编码知识的模式无法扩展。这一教训至今仍有价值——任何依赖人工维护规则库的AI系统，注定会随时间失效。</p>
      <span class="cite">来源：Shortliffe, E.H. (1976). Computer-Based Medical Consultations: MYCIN. Elsevier</span>
    </div>

    <div class="tl-item">
      <div class="tl-phase">第一次AI寒冬 &middot; 1987-1993</div>
      <h3>预期破灭与资金枯竭</h3>
      <p>专家系统的局限性暴露后，政府和企业大幅削减AI研究经费。日本"第五代计算机"项目宣告失败，AI研究人员纷纷回避"人工智能"这个标签。这段历史警示管理者：<strong>对新技术的过度承诺和不切实际的预期，最终会导致信任崩塌</strong>。</p>
    </div>

    <div class="tl-item">
      <div class="tl-phase">第二次浪潮 &middot; 1993-2011</div>
      <h3>统计学习与机器学习时代</h3>
      <p><strong>核心思想：</strong>从"编码规则"转向"从数据中学习模式"。</p>
      <ul>
        <li><strong>1997年</strong> IBM深蓝击败国际象棋世界冠军卡斯帕罗夫——证明机器在封闭规则系统中可超越人类</li>
        <li><strong>2001年</strong> 随机森林算法发表，成为医疗预测模型最常用的算法之一</li>
        <li><strong>2006年</strong> Hinton发表深度信念网络论文，"深度学习"概念诞生</li>
        <li><strong>2009年</strong> ImageNet数据集发布，为计算机视觉提供了大规模标准化训练数据</li>
        <li><strong>2011年</strong> IBM Watson赢得Jeopardy!问答节目——自然语言处理首次大规模示范</li>
      </ul>
      <p style="margin-top:.5rem"><strong>对医疗的影响：</strong>SVM、随机森林等算法结合电子健康档案（EHR）的普及，催生了疾病风险预测、药物不良反应检测等早期应用。但这些模型主要处理结构化数据（如实验室检测值），对影像、文本等非结构化数据的处理能力有限。</p>
    </div>

    <div class="tl-item">
      <div class="tl-phase">第三次浪潮 &middot; 2012-至今</div>
      <h3>深度学习与大模型时代</h3>
      <p><strong>核心突破：</strong>GPU算力爆发 + 海量数据 + 深度神经网络三者合力，AI在感知（视觉、语音、语言）领域实现质变。</p>
      <ul>
        <li><strong>2012年</strong> AlexNet赢得ImageNet竞赛，图像识别错误率从26%降至16%——深度学习时代正式开启</li>
        <li><strong>2016年</strong> AlphaGo击败世界围棋冠军——证明AI可在极度复杂的策略空间超越人类</li>
        <li><strong>2017年</strong> Google发表"Attention Is All You Need"——Transformer架构诞生，奠定了后来所有大语言模型的基础</li>
        <li><strong>2020-2024年</strong> GPT-3/4、Claude、Gemini等大语言模型相继发布，AI从"感知"跨越到"生成"和"推理"</li>
        <li><strong>2024-2025年</strong> AI Agent（智能体）兴起，AI从"回答问题"进化到"自主完成任务"</li>
      </ul>
      <p style="margin-top:.5rem"><strong>对医疗的影响：</strong>深度学习使AI能直接处理影像、病理切片、基因组数据等复杂非结构化信息。大语言模型则使AI能理解和生成临床文本、辅助科研、与患者自然对话。医疗AI从"辅助工具"开始向"智能助手"甚至"自主代理"演进。</p>
      <span class="cite">来源：LeCun, Bengio & Hinton, "Deep Learning", Nature, 2015; Vaswani et al., "Attention Is All You Need", NeurIPS, 2017</span>
    </div>
  </div>

  <div class="tip">
    <strong>&#x1F4A1; 管理者记住一条规律：</strong>AI每次大突破都源自"算力+数据+算法"三要素同时突破。管理者在评估AI产品时，也可以用这三个维度检验：它用了多少数据训练？在什么算力上运行？算法是否经过同行评审？如果供应商无法回答这三个问题，请保持警惕。
  </div>

  <!-- 2.2 -->
  <div class="section-title">2.2 三个核心概念：管理者必须理解</div>

  <p style="margin-bottom:1rem">你不需要成为AI工程师，但以下三个概念是理解AI产品、评估AI方案、与技术团队沟通的基础：</p>

  <div class="grid-3">
    <div class="card" style="border-top:3px solid var(--blue)">
      <h3>&#x1F4CA; 机器学习（Machine Learning）</h3>
      <p><strong>一句话理解：</strong>让计算机从历史数据中自动发现规律，而不是人为编写规则。</p>
      <p><strong>核心特点：</strong></p>
      <ul style="font-size:.88rem;margin:.5rem 0">
        <li>需要大量标注数据进行"训练"</li>
        <li>模型质量高度依赖数据质量</li>
        <li>传统ML适合结构化数据（表格、数值）</li>
      </ul>
      <p><strong>医疗案例：</strong>基于患者的年龄、血压、血脂、血糖等指标，预测未来5年心血管事件风险。Framingham风险评分就是早期的"机器学习"应用。</p>
      <p><strong>管理者需知：</strong>当供应商说"我们的AI准确率95%"时，追问"训练数据来自哪里？规模多大？与我们医院的患者群体是否匹配？"</p>
    </div>
    <div class="card" style="border-top:3px solid var(--purple)">
      <h3>&#x1F9E0; 深度学习（Deep Learning）</h3>
      <p><strong>一句话理解：</strong>机器学习的一个子集，使用多层神经网络自动从原始数据（影像、文本、声音）中提取特征。</p>
      <p><strong>核心突破：</strong></p>
      <ul style="font-size:.88rem;margin:.5rem 0">
        <li>无需人工设计特征，网络自动学习</li>
        <li>擅长处理非结构化数据（影像、声音、文本）</li>
        <li>需要大量GPU算力和海量训练数据</li>
      </ul>
      <p><strong>医疗案例：</strong>Google Health的乳腺X线AI——直接从像素级别学习识别癌变特征，假阳性率降低5.7%（美国数据），假阴性率降低9.4%（英国数据）。</p>
      <p><strong>管理者需知：</strong>深度学习是当前医疗影像AI的核心技术，但它是"黑盒"——无法解释为什么做出某个判断。这对临床信任和监管审批都是重要挑战。</p>
      <span class="cite">来源：McKinney等, Nature, 2020</span>
    </div>
    <div class="card" style="border-top:3px solid var(--green)">
      <h3>&#x1F4DD; 大语言模型（LLM）</h3>
      <p><strong>一句话理解：</strong>在海量文本上训练的超大规模深度学习模型，能理解和生成人类语言。GPT-4、Claude、Gemini都是LLM。</p>
      <p><strong>核心能力：</strong></p>
      <ul style="font-size:.88rem;margin:.5rem 0">
        <li>自然语言对话与文本生成</li>
        <li>少样本/零样本学习（无需针对每个任务单独训练）</li>
        <li>上下文理解与多步骤推理</li>
        <li>代码生成与工具调用</li>
      </ul>
      <p><strong>医疗案例：</strong>GPT-4通过美国执照医师考试（USMLE）所有三个阶段，分数超过大多数医学生。Med-PaLM 2在医学问答基准上达到"专家级"水平。</p>
      <p><strong>管理者需知：</strong>LLM最大的风险是"幻觉"——它可以自信地生成完全错误的医学信息。任何将LLM用于临床场景的方案，都必须有人类审核环节。</p>
      <span class="cite">来源：Kung等, PLOS Digital Health, 2023; Singhal等, Nature, 2023</span>
    </div>
  </div>

  <div class="table-wrap">
    <table>
      <tr><th>维度</th><th>传统机器学习</th><th>深度学习</th><th>大语言模型</th></tr>
      <tr><td>数据类型</td><td>结构化（表格、数值）</td><td>非结构化（影像、语音）</td><td>文本、代码、多模态</td></tr>
      <tr><td>特征工程</td><td>需要人工设计</td><td>自动学习特征</td><td>预训练+微调</td></tr>
      <tr><td>训练数据量</td><td>千-万级</td><td>万-百万级</td><td>万亿token级</td></tr>
      <tr><td>算力需求</td><td>CPU即可</td><td>需要GPU</td><td>需要GPU集群</td></tr>
      <tr><td>可解释性</td><td>较高</td><td>低（黑盒）</td><td>极低（更大黑盒）</td></tr>
      <tr><td>医疗应用</td><td>风险评分、预测模型</td><td>影像诊断、病理分析</td><td>文档生成、对话助手、科研</td></tr>
      <tr><td>主要风险</td><td>特征选择偏差</td><td>数据偏差、不可解释</td><td>幻觉、隐私泄露</td></tr>
    </table>
  </div>

  <!-- 2.3 -->
  <div class="section-title">2.3 AI的五大技术特征：管理视角解读</div>

  <p style="margin-bottom:1rem">管理者不需要理解AI的数学原理，但需要理解AI技术的五个核心特征，因为它们直接影响管理决策：</p>

  <div class="grid-3">
    <div class="card">
      <h3>&#x1F4E6; 特征一：数据依赖性</h3>
      <p>AI的性能取决于训练数据的质量和数量。"垃圾进，垃圾出"（Garbage In, Garbage Out）在AI时代比任何时候都更为真实。</p>
      <p><strong>管理含义：</strong>AI项目的第一步不是选算法，而是评估你的数据质量。数据治理能力是AI战略的基石。如果你的医院HIS系统数据混乱、编码不统一、缺失率高，任何AI产品都难以发挥预期效果。</p>
    </div>
    <div class="card">
      <h3>&#x1F50D; 特征二：模式识别能力</h3>
      <p>AI擅长在海量数据中发现人类难以察觉的模式和关联，但它找到的是"相关性"而非"因果性"。</p>
      <p><strong>管理含义：</strong>AI可能发现"某种实验室指标组合与不良事件相关"，但无法解释"为什么"。管理者必须确保临床团队理解这一区别，避免过度依赖AI的"发现"做因果推断。</p>
    </div>
    <div class="card">
      <h3>&#x2699;&#xFE0F; 特征三：持续学习需求</h3>
      <p>AI模型不是一次性产品——医学知识更新、疾病谱变化、用药指南修订都要求模型持续更新。</p>
      <p><strong>管理含义：</strong>AI产品的"持续维护成本"通常占总成本的40-60%。采购决策中不能只看初始报价，必须评估全生命周期成本（TCO），包括数据更新、模型再训练、系统升级等。</p>
    </div>
    <div class="card">
      <h3>&#x1F513; 特征四：黑盒特性</h3>
      <p>越复杂的AI模型（尤其是深度学习和LLM），其决策过程越不透明。这在医疗场景中带来信任和监管的双重挑战。</p>
      <p><strong>管理含义：</strong>在选择AI产品时，优先考虑提供可解释性功能的方案（如注意力热图、置信度评分、决策路径展示）。FDA已将可解释性纳入高风险AI医疗器械的审批标准之一。</p>
    </div>
    <div class="card">
      <h3>&#x1F310; 特征五：规模效应</h3>
      <p>AI的边际成本趋近于零——训练好一个模型后，多服务一个患者几乎不增加成本。这使AI天然具有"规模化"潜力。</p>
      <p><strong>管理含义：</strong>AI在基层医疗机构的价值可能大于顶级三甲——因为基层最缺优质医疗资源，而AI可以零边际成本复制专家能力。这对分级诊疗政策有深远影响。</p>
    </div>
  </div>

  <!-- 2.4 大语言模型与Vibe Coding -->
  <div class="section-title">2.4 大语言模型与Vibe Coding：从程序员到全民造物</div>

  <p style="margin-bottom:1rem">2024-2025年，一个全新的概念正在改变软件开发的基本范式——<strong>Vibe Coding</strong>（氛围编程）。简单来说，就是用自然语言描述你想要什么，AI帮你写代码。</p>

  <div class="case-box">
    <div class="case-title">&#x1F4CC; 什么是Vibe Coding？</div>
    <p>Vibe Coding是由Andrej Karpathy（前特斯拉AI总监、OpenAI联合创始人）在2025年初提出的概念。核心含义是：<strong>你不需要写代码，你只需要"感觉"（vibe）你想要什么，然后通过自然语言对话，让AI帮你实现</strong>。</p>
    <p style="margin-top:.5rem">"There's a new kind of coding I call 'vibe coding', where you fully give in to the vibes, embrace exponentials, and forget that the code even exists." — Andrej Karpathy, 2025.02</p>
    <span class="cite">来源：Andrej Karpathy, Twitter/X, 2025年2月</span>
  </div>

  <div class="compare-box">
    <div class="compare-side old">
      <h4>&#x274C; 过去的认知</h4>
      <ul>
        <li>代码 = 核心门槛</li>
        <li>工程师 = 产品的主人</li>
        <li>技术团队 = 数字化能力</li>
        <li>半年开发周期 = 正常</li>
      </ul>
    </div>
    <div class="compare-side new">
      <h4>&#x2705; 现在的现实</h4>
      <ul>
        <li>清晰的需求 = 核心门槛</li>
        <li>懂业务的人 = 产品的主人</li>
        <li>表达能力 = 数字化能力</li>
        <li>一段对话 = 一款原型产品</li>
      </ul>
    </div>
  </div>

  <p style="font-size:.9rem;color:#555;margin:1rem 0">这对医疗管理者意味着什么？意味着<strong>你可以直接参与数字工具的原型开发</strong>——不需要等IT部门排期，不需要花数百万采购定制系统。用一段自然语言对话，你就能造出满足特定管理需求的原型工具。本课程第四章的"糖小智"案例，就是一个MBA学生用AI对话造出的完整AI医疗助手。</p>

  <!-- 2.5 AI开发工具的演进 -->
  <div class="section-title">2.5 AI开发工具的演进：从辅助到替代</div>

  <p style="margin-bottom:1rem">从2021年GitHub Copilot问世到2025年AI智能体时代，AI开发工具正在以惊人的速度演进。以下八个里程碑产品，勾勒出"代码辅助→对话编程→自主开发"的完整演进路径：</p>

  <div class="tool-grid">
    <div class="tool-card">
      <div class="tc-badge">2021.06 &middot; 代码补全</div>
      <h4>&#x26A1; GitHub Copilot</h4>
      <div class="tc-maker">Microsoft &times; OpenAI</div>
      <p>首个大规模商用AI编程助手，基于Codex（GPT-3变体）。将代码补全从"词组级"升级到"函数级"，GitHub调查显示开发者使用Copilot后编码效率提升约55%。</p>
      <p>对医疗IT行业的影响：医院信息系统（HIS）的二次开发周期从月级压缩到周级，小型定制需求不再需要外包。</p>
      <span class="cite">来源：GitHub Blog, "GitHub Copilot research recitation", 2023; Peng et al., arXiv 2302.06590</span>
    </div>
    <div class="tool-card green">
      <div class="tc-badge">2022.11 &middot; 对话AI</div>
      <h4>&#x1F916; ChatGPT</h4>
      <div class="tc-maker">OpenAI</div>
      <p>基于RLHF（人类反馈强化学习）的对话革命，60天用户破亿，创造人类产品史上最快增长纪录。不仅是聊天工具，更是通用知识助手——医学文献综述、病历撰写辅助、科研假设生成等场景爆发。</p>
      <p>GPT-4通过USMLE所有阶段考试，在医学问答基准上达到"专家级"水平。这标志着LLM首次在医学知识层面展示了与人类专家可比的能力。</p>
      <span class="cite">来源：OpenAI Blog, 2022; Nori等, "Capabilities of GPT-4 on Medical Challenge Problems", arXiv, 2023</span>
    </div>
    <div class="tool-card orange">
      <div class="tc-badge">2023.03 &middot; 宪法AI</div>
      <h4>&#x1F99E; Claude 大龙虾</h4>
      <div class="tc-maker">Anthropic</div>
      <p>Constitutional AI + RLHF双重对齐机制，安全性设计领先业界。拥有200K超长上下文窗口（约15万字），特别擅长需要分析大量文档的医疗场景——如完整临床指南解读、多篇文献综合分析、长篇病历摘要生成等。</p>
      <p>Claude以"大龙虾"（&#x1F99E;）为社区昵称，其logo形态像龙虾钳子。在医疗AI安全性评测中，Claude的"拒绝不确定回答"能力显著优于竞品，减少了医疗场景中的"幻觉"风险。</p>
      <span class="cite">来源：Anthropic, "Claude's Constitution", 2023; Anthropic Blog, 2024</span>
    </div>
    <div class="tool-card cyan">
      <div class="tc-badge">2023.09 &middot; IDE重构</div>
      <h4>&#x1F3AF; Cursor</h4>
      <div class="tc-maker">Anysphere</div>
      <p>以AI为核心重新设计的代码编辑器，支持全代码库上下文对话和多文件编辑。告别逐行写代码的时代——开发者只需用自然语言描述需求，Cursor自动理解整个项目结构并生成代码。</p>
      <p>对医疗软件开发的影响：医疗信息化团队使用Cursor后，从需求到原型的周期从2周缩短到2天，小型功能模块的开发效率提升3-5倍。</p>
      <span class="cite">来源：Cursor Blog, 2024; TechCrunch报道, 2024</span>
    </div>
    <div class="tool-card purple">
      <div class="tc-badge">2023-24 &middot; 工作流</div>
      <h4>&#x1F517; AI工作流平台</h4>
      <div class="tc-maker">Dify / n8n / Zapier AI</div>
      <p>无代码/低代码AI工作流编排平台。医院IT团队（甚至业务人员）可通过拖拽方式搭建AI工作流——患者随访自动化、智能分诊、检验报告解读、科室数据周报等，部署周期从月缩短到天。</p>
      <p>Dify等开源平台支持本地化部署，满足医疗数据不出院的安全要求。这使基层医院也能低成本获得AI能力。</p>
    </div>
    <div class="tool-card amber">
      <div class="tc-badge">2024.04 &middot; 云端开发</div>
      <h4>&#x2601;&#xFE0F; Copilot Workspace</h4>
      <div class="tc-maker">GitHub &times; Microsoft</div>
      <p>从Issue描述直接生成完整Pull Request的云端开发环境。AI参与需求分析、方案设计、代码实现、测试生成的全链路，开启"意图驱动开发"时代。</p>
      <p>对医疗IT的影响：医院信息科可以直接用中文描述需求（如"增加药品库存低于安全线时自动发送短信提醒"），系统自动生成完整的代码变更方案。</p>
      <span class="cite">来源：GitHub Blog, "Copilot Workspace Technical Preview", 2024</span>
    </div>
    <div class="tool-card purple">
      <div class="tc-badge">2025.02 &middot; 自主编程</div>
      <h4>&#x1F4BB; Claude Code</h4>
      <div class="tc-maker">Anthropic</div>
      <p>终端原生的AI编程智能体，可自主读写文件、搜索代码库、执行测试、提交代码。它不是"辅助工具"，而是"AI开发者"——你描述目标，它独立完成从分析到实现的完整过程。</p>
      <p><strong>本课程第四章的糖小智，就是用Claude Code开发的。</strong>一个不会编程的MBA学生，通过与Claude Code的对话，在数天内生成了4,027行代码的完整AI医疗助手——从数据库设计到用户界面，全部由AI自主完成。</p>
      <span class="cite">来源：Anthropic Blog, "Introducing Claude Code", 2025.02</span>
    </div>
    <div class="tool-card red">
      <div class="tc-badge">2024-25 &middot; AI智能体</div>
      <h4>&#x1F30A; Cline / Windsurf</h4>
      <div class="tc-maker">Codeium等</div>
      <p>新一代AI编程智能体代表，支持多步骤自主操作、工具调用和多智能体协作开发。医疗软件从"人写代码"向"人监督AI写代码"的范式迁移正在加速。</p>
      <p>Devin（Cognition Labs）更进一步宣称是"第一个AI软件工程师"，虽然目前能力仍有局限，但方向已经明确：<strong>软件开发正在从"人力密集型"转向"AI驱动型"</strong>。</p>
    </div>
  </div>

  <div class="insight">
    <p><strong>&#x1F4A1; 关键趋势：</strong>AI开发工具的演进路径非常清晰——<strong>从补全到对话，从对话到自主，从单点到全流程</strong>。对医疗管理者而言，这意味着"定制化数字工具"的成本正在断崖式下降。三年前需要一个IT团队开发半年的系统，现在可能一个懂业务的人用AI对话几天就能完成原型。IT采购的底层逻辑正在改变。</p>
  </div>

  <!-- 2.6 学术里程碑 -->
  <div class="section-title">2.6 改变时代的学术里程碑</div>

  <p style="margin-bottom:1rem">以下七个学术突破，直接推动了AI在医疗领域的应用进程。管理者不需要理解它们的数学细节，但需要知道它们为什么重要：</p>

  <div class="milestone-row">
    <div class="ms-item">
      <div class="ms-year">2012</div>
      <div class="ms-name">AlexNet</div>
      <div class="ms-desc">ImageNet竞赛错误率从26%降至16%，深度卷积网络时代开启<br><span class="cite">Krizhevsky等, NeurIPS 2012</span></div>
    </div>
    <div class="ms-item" style="border-top-color:var(--blue)">
      <div class="ms-year" style="color:var(--blue)">2016</div>
      <div class="ms-name">AlphaGo</div>
      <div class="ms-desc">强化学习击败世界围棋冠军，证明AI可在复杂策略场景超越人类<br><span class="cite">Silver等, Nature, 2016</span></div>
    </div>
    <div class="ms-item">
      <div class="ms-year">2017</div>
      <div class="ms-name">Transformer</div>
      <div class="ms-desc">"Attention Is All You Need"，奠定GPT/BERT/LLM全部基础<br><span class="cite">Vaswani等, NeurIPS 2017</span></div>
    </div>
    <div class="ms-item" style="border-top-color:var(--green)">
      <div class="ms-year" style="color:var(--green)">2018</div>
      <div class="ms-name">BERT</div>
      <div class="ms-desc">双向预训练语言模型，NLP11项任务SOTA，医疗文本挖掘质变<br><span class="cite">Devlin等, NAACL 2019</span></div>
    </div>
    <div class="ms-item" style="border-top-color:var(--orange)">
      <div class="ms-year" style="color:var(--orange)">2020</div>
      <div class="ms-name">GPT-3</div>
      <div class="ms-desc">1750亿参数，少样本学习，开启AIGC医疗探索<br><span class="cite">Brown等, NeurIPS 2020</span></div>
    </div>
    <div class="ms-item" style="border-top-color:var(--red)">
      <div class="ms-year" style="color:var(--red)">2021</div>
      <div class="ms-name">AlphaFold2</div>
      <div class="ms-desc">破解蛋白质折叠50年难题，预测2.2亿蛋白结构，荣获2024诺贝尔化学奖<br><span class="cite">Jumper等, Nature, 2021</span></div>
    </div>
    <div class="ms-item" style="border-top-color:var(--teal)">
      <div class="ms-year" style="color:var(--teal)">2022</div>
      <div class="ms-name">ChatGPT</div>
      <div class="ms-desc">RLHF对齐，60天破亿用户，通用对话AI进入大众视野<br><span class="cite">OpenAI, 2022.11</span></div>
    </div>
  </div>
  <span class="cite">来源：各原始论文，Google Scholar，Nature Index，诺贝尔奖官方公告</span>

  <!-- 2.7 最新动态 -->
  <div class="section-title">2.7 2024-2025年最新发展动态</div>

  <div class="grid-3">
    <div class="card">
      <h3>&#x1F4DD; 医疗文档自动化</h3>
      <p>语音转病历（如Nuance DAX Copilot，已被微软收购整合到Epic EHR中）已在美国超3000家医院部署。医生文档时间减少约45%，患者满意度提升（因为医生看屏幕时间减少了）。</p>
      <p>在中国，科大讯飞的AI语音病历系统已在超500家医院试点，但中文医学术语的识别准确率仍有提升空间（约92% vs 英文的97%）。</p>
      <span class="cite">来源：Nuance Communications 2023年报；Microsoft + Epic合作公告, 2024；科大讯飞2023年年报</span>
    </div>
    <div class="card">
      <h3>&#x1F52C; AI科研加速</h3>
      <p>2024年谷歌DeepMind发布AlphaFold3，不仅能预测蛋白质结构，还能预测蛋白质与DNA/RNA/小分子的复合物结构，为药物研发打开新维度。</p>
      <p>Insilico Medicine用AI将抗纤维化候选药物研发周期从5年压缩至18个月，其ISM001-055已进入Phase II临床。</p>
      <span class="cite">来源：Abramson等, Nature, 2024 (AlphaFold3)；Ren等, Nature Biotechnology, 2023 (Insilico)</span>
    </div>
    <div class="card">
      <h3>&#x1F393; 医学教育变革</h3>
      <p>多所医学院开始将AI工具纳入课程。哈佛医学院2024年秋季新增"AI in Medicine"必修课，约翰霍普金斯大学允许学生在特定作业中使用Claude/GPT辅助文献综述。</p>
      <p>争议焦点：AI是否会弱化学生的基础临床推理能力？如何评估"AI辅助下的学习成果"？</p>
    </div>
    <div class="card">
      <h3>&#x1F50A; 多模态AI突破</h3>
      <p>GPT-4V、Gemini等多模态大模型可同时处理文本、图像、视频和音频。在医疗场景中，这意味着AI可以同时分析患者的CT影像、实验室报告和临床笔记——从"单维度分析"进化到"多维度综合判断"。</p>
      <p>Google Health的Med-Gemini在多项多模态医学基准上创下新纪录，但距离真正的临床部署仍需更多验证。</p>
      <span class="cite">来源：Yang等, "Advancing Multimodal Medical Capabilities of Gemini", arXiv, 2024</span>
    </div>
    <div class="card">
      <h3>&#x1F916; AI Agent兴起</h3>
      <p>2024-2025年最显著的趋势是AI Agent（智能体）：AI不再只是"回答问题"，而是可以"自主完成任务"——自动收集数据、执行分析、生成报告、甚至操作软件界面。</p>
      <p>在医疗场景中，AI Agent可能实现：自动监测患者数据→发现异常→查阅最新指南→生成干预建议→通知值班医生。这是一个从"工具"到"助手"的质变。</p>
    </div>
    <div class="card">
      <h3>&#x1F6E1;&#xFE0F; 监管加速</h3>
      <p>2024年，欧盟《AI法案》正式通过，将医疗AI列为"高风险"类别，要求强制性合规评估。中国NMPA继续加速审批，截至2024年底已批准超130个AI医疗产品。</p>
      <p>美国FDA建立了"预确定变更控制计划"（PCCP），允许AI产品在预先批准的范围内持续学习和更新，解决了"持续学习型AI如何监管"的难题。</p>
      <span class="cite">来源：EU AI Act, 2024; NMPA官网; FDA Guidance on PCCP for AI/ML-Based SaMD, 2023</span>
    </div>
  </div>

  <!-- Discussion B -->
  <div class="discussion">
    <div class="disc-label">&#x1F4AC; 讨论 B &middot; 来自管理者的第一问 &middot; 15分钟</div>
    <div class="disc-q">如果一个MBA学生可以用AI在几天内造出一个医疗管理工具……</div>
    <div class="disc-sub">请各组选择一个角度讨论（3选1）：</div>
    <div class="grid-3" style="margin-top:.8rem">
      <div class="card" style="border-top:3px solid var(--blue)">
        <h3>角度A：采购方</h3>
        <p>医疗机构还需要花几百万采购IT系统吗？供应商的谈判筹码会发生什么变化？什么场景适合自研原型，什么场景仍需要专业供应商？</p>
      </div>
      <div class="card" style="border-top:3px solid var(--orange)">
        <h3>角度B：供应商</h3>
        <p>传统医疗IT公司的护城河还在吗？如何应对能力的"平民化"？你们的核心竞争力需要如何重新定义？</p>
      </div>
      <div class="card" style="border-top:3px solid var(--green)">
        <h3>角度C：政策方</h3>
        <p>AI生成的医疗工具，监管边界在哪里？谁来为数据安全和临床风险负责？现有的医疗器械监管框架够用吗？</p>
      </div>
    </div>
  </div>

</section>
</div>
</div>
"""

with open(r"C:\Users\ROG\diabetes_agent\build_parts\ch2.html", "w", encoding="utf-8") as f:
    f.write(CH2)
print("ch2.html OK", len(CH2.encode('utf-8')))
