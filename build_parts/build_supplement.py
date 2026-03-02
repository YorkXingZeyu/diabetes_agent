# -*- coding: utf-8 -*-
"""Supplementary content: additional cases, glossary, references, management tools"""

SUPP = """
<!-- ═══════════════════════ SUPPLEMENTARY ═══════════════════════ -->
<section id="supplement" style="max-width:1100px">
  <div class="ch-label">附录</div>
  <h2 class="ch-title">附录：深度参考资料与管理工具箱</h2>
  <p class="ch-sub">为MBA学员提供延伸学习材料、术语表、评估工具与全球标杆案例库</p>
  <div class="divider"></div>

  <!-- A. 全球AI医疗标杆案例库 -->
  <div class="section-title">A. 全球AI医疗标杆案例库</div>

  <p style="margin-bottom:1rem">以下12个案例覆盖AI医疗的不同细分领域和不同发展阶段，供管理者在评估自身机构AI战略时参考对标：</p>

  <div class="grid-2">
    <div class="card" style="border-left:4px solid var(--blue)">
      <h3>&#x1F3E5; 梅奥诊所（Mayo Clinic, 美国）</h3>
      <p><strong>AI战略定位：</strong>全院级AI平台化战略。2019年与Google Health建立战略合作，成立独立AI中心（Center for Digital Health）。</p>
      <p><strong>核心应用：</strong>AI心电图（Nature Medicine 2019）、数字病理、运营优化、患者体验。Mayo拥有超过800万份结构化病历数据，是全球最优质的AI训练数据集之一。</p>
      <p><strong>管理启示：</strong>大型学术医疗中心应将AI视为"平台能力"而非"单点工具"，数据资产是最大的战略壁垒。</p>
      <span class="cite">来源：Mayo Clinic Platform官网；Attia等, Nature Medicine, 2019</span>
    </div>
    <div class="card" style="border-left:4px solid var(--green)">
      <h3>&#x1F30D; Moorfields眼科医院（英国NHS）</h3>
      <p><strong>AI战略定位：</strong>聚焦单一病种（眼科）的AI深度合作模式。2016年起与DeepMind合作开发眼底AI。</p>
      <p><strong>核心应用：</strong>AI诊断50+种眼疾，准确率与顶级眼科专家相当。2023年开始在NHS全国推广部署。</p>
      <p><strong>管理启示：</strong>与AI研究机构的合作需要谨慎设计数据共享协议——Moorfields与DeepMind的合作曾因数据共享范围过大引发隐私争议，后经信息专员办公室调查整改。</p>
      <span class="cite">来源：De Fauw等, Nature Medicine, 2018; ICO Investigation Report, 2017</span>
    </div>
    <div class="card" style="border-left:4px solid var(--orange)">
      <h3>&#x1F1E8;&#x1F1F3; 广州妇女儿童医疗中心</h3>
      <p><strong>AI战略定位：</strong>中国最早系统性部署AI的妇儿专科医院之一。</p>
      <p><strong>核心应用：</strong>AI辅助儿科分诊（准确率超85%，门诊等待时间缩短约35分钟）；新生儿疾病筛查AI；产前超声AI辅助。2019年其AI诊断系统论文发表在Nature Medicine上，实现了基于EHR数据的自动诊断。</p>
      <p><strong>管理启示：</strong>专科医院由于数据标准化程度高、病种相对集中，是AI落地的理想场景。</p>
      <span class="cite">来源：Liang等, Nature Medicine, 2019</span>
    </div>
    <div class="card" style="border-left:4px solid var(--purple)">
      <h3>&#x1F1F8;&#x1F1EC; 新加坡国家眼科中心（SNEC）</h3>
      <p><strong>AI战略定位：</strong>政府主导的全国性AI筛查网络。</p>
      <p><strong>核心应用：</strong>在全国社区诊所部署眼底AI（SELENA+），覆盖所有糖尿病患者年度眼底筛查。AI处理初筛，仅将异常结果转诊至眼科专家，筛查效率提升约10倍。</p>
      <p><strong>管理启示：</strong>政府顶层设计+全国统一标准+AI赋能基层，是"AI助力分级诊疗"的最佳实践之一。</p>
      <span class="cite">来源：Ting等, JAMA, 2017; SingHealth Annual Report 2023</span>
    </div>
    <div class="card" style="border-left:4px solid var(--red)">
      <h3>&#x1F1F5;&#x1F1F1; Infermedica（波兰）</h3>
      <p><strong>AI战略定位：</strong>面向全球的AI症状检查与分诊SaaS平台。</p>
      <p><strong>核心应用：</strong>基于贝叶斯网络的智能问诊引擎，支持30+种语言，已被Microsoft、Allianz等巨头集成。每年处理超过1亿次问诊交互。</p>
      <p><strong>管理启示：</strong>AI分诊的商业模式不一定是卖给医院——可以是To B（保险公司）或To C（健康管理APP），管理者需要看到更广泛的价值网络。</p>
    </div>
    <div class="card" style="border-left:4px solid var(--amber)">
      <h3>&#x1F1EF;&#x1F1F5; 日本国立癌症中心</h3>
      <p><strong>AI战略定位：</strong>AI辅助内镜诊断的全球领导者。</p>
      <p><strong>核心应用：</strong>消化道内镜AI（检测胃癌、结肠息肉），多项研究发表在Lancet和Gastroenterology。AI辅助可使内镜医生的腺瘤检出率（ADR）提升约15-30%。</p>
      <p><strong>管理启示：</strong>对于内镜、超声等操作者依赖性强的检查，AI的价值在于"质量均一化"——减少不同操作者之间的质量差异。</p>
      <span class="cite">来源：Mori等, Annals of Internal Medicine, 2018</span>
    </div>
    <div class="card" style="border-left:4px solid var(--teal)">
      <h3>&#x1F48A; Recursion Pharmaceuticals（美国）</h3>
      <p><strong>AI战略定位：</strong>AI驱动的药物研发平台公司。</p>
      <p><strong>核心应用：</strong>建立了全球最大的细胞显微影像数据库（超过19PB），使用计算机视觉分析药物对细胞的影响。已建立超40条药物管线，多个进入临床阶段。与拜耳、罗氏等达成合作。</p>
      <p><strong>管理启示：</strong>AI药物研发公司的核心竞争力不是算法（算法可复制），而是独有的高质量数据集（数据有壁垒）。</p>
      <span class="cite">来源：Recursion Pharmaceuticals 2024 Annual Report; Bray等, Nature Communications, 2023</span>
    </div>
    <div class="card" style="border-left:4px solid var(--sky)">
      <h3>&#x1F1E8;&#x1F1F3; 平安好医生/平安健康</h3>
      <p><strong>AI战略定位：</strong>中国最大的互联网医疗+AI健康管理平台。</p>
      <p><strong>核心应用：</strong>AI辅助分诊（日均服务超100万人次）、智能随访、慢病管理。其AI分诊系统在皮肤科和儿科的准确率超过90%，有效缓解基层医疗资源不足。</p>
      <p><strong>管理启示：</strong>互联网医疗+AI的模式在中国有独特优势——14亿人口的基数使得AI训练数据充沛，且"看病难"的刚需驱动用户接受度高。</p>
      <span class="cite">来源：平安健康2023年报；弗若斯特沙利文报告</span>
    </div>
    <div class="card" style="border-left:4px solid var(--navy)">
      <h3>&#x1F1EE;&#x1F1F1; Viz.ai（以色列/美国）</h3>
      <p><strong>AI战略定位：</strong>急诊AI流程优化——缩短从发病到治疗的"黄金时间窗"。</p>
      <p><strong>核心应用：</strong>脑卒中AI（获FDA突破性设备认定）——自动分析CT影像，在6分钟内完成LVO（大血管闭塞）检测并直接通知神经科医生，跳过传统层层报告流程。入院到治疗时间平均缩短53分钟。</p>
      <p><strong>管理启示：</strong>AI的价值不仅在于"看得准"，更在于"快"——在急诊场景中，AI的核心贡献是重构信息流转路径，而非替代医生判断。</p>
      <span class="cite">来源：Morey等, Stroke, 2021; Viz.ai获FDA De Novo批准, 2018</span>
    </div>
    <div class="card" style="border-left:4px solid var(--green)">
      <h3>&#x1F1E8;&#x1F1F3; 腾讯觅影</h3>
      <p><strong>AI战略定位：</strong>腾讯医疗AI旗舰产品，连接腾讯AI Lab和多家顶级医院。</p>
      <p><strong>核心应用：</strong>覆盖肺结节、结直肠息肉、眼底、宫颈癌等多个影像AI模块，已在超2000家医院部署。2020年新冠疫情期间，CT肺炎AI辅助诊断在武汉多家方舱医院使用，单次分析仅需数秒。</p>
      <p><strong>管理启示：</strong>科技巨头进入医疗AI具有平台优势（云计算+数据+流量），但面临"懂技术不懂临床"的落地挑战——医院端的需求响应速度是关键差异化因素。</p>
      <span class="cite">来源：腾讯觅影官网；中国信息通信研究院《AI医疗影像白皮书》2022</span>
    </div>
    <div class="card" style="border-left:4px solid var(--orange)">
      <h3>&#x1F1FA;&#x1F1F8; Tempus AI（美国）</h3>
      <p><strong>AI战略定位：</strong>精准医疗数据与AI分析平台，2024年IPO估值超60亿美元。</p>
      <p><strong>核心应用：</strong>为肿瘤学家提供基因组+临床数据的AI分析服务，帮助匹配最佳治疗方案和临床试验。已积累超过70万份去标识化的临床-分子配对数据集。</p>
      <p><strong>管理启示：</strong>"数据+AI"的精准医疗平台模式可能比单一AI诊断工具有更大的商业价值——它创造了数据飞轮效应。</p>
      <span class="cite">来源：Tempus AI S-1 Filing, 2024; NASDAQ IPO资料</span>
    </div>
    <div class="card" style="border-left:4px solid var(--purple)">
      <h3>&#x1F1E8;&#x1F1F3; 推想科技（Infervision）</h3>
      <p><strong>AI战略定位：</strong>中国AI医疗影像出海先锋。</p>
      <p><strong>核心应用：</strong>胸部CT AI已获NMPA三类医疗器械注册证和欧盟CE-MDR认证，出口至日本、东南亚多国。日处理超10万例影像。2023年与日本佳能医疗合作，进入日本市场。</p>
      <p><strong>管理启示：</strong>AI医疗产品的国际化需要同时解决技术适配（不同人群的数据差异）和监管适配（各国认证体系不同）两个维度。</p>
      <span class="cite">来源：推想科技官网；NMPA医疗器械审批公告；日本厚生劳动省PMDA批准公告</span>
    </div>
  </div>

  <!-- B. 管理者AI评估工具箱 -->
  <div class="section-title">B. 管理者AI评估工具箱</div>

  <h3 style="font-size:1rem;color:var(--navy);margin:1.5rem 0 1rem">B.1 AI项目五维评估矩阵</h3>
  <p style="margin-bottom:1rem">在评估一个AI项目或产品时，管理者可使用以下五维框架进行系统打分（每维1-5分）：</p>

  <div class="table-wrap">
    <table>
      <tr><th>评估维度</th><th>核心问题</th><th>1分（差）</th><th>3分（中）</th><th>5分（优）</th></tr>
      <tr>
        <td><strong>临床价值</strong></td>
        <td>是否真正解决临床痛点？</td>
        <td>解决"伪需求"</td>
        <td>锦上添花</td>
        <td>解决刚需，显著提升质量/效率</td>
      </tr>
      <tr>
        <td><strong>证据等级</strong></td>
        <td>有多少可信的验证数据？</td>
        <td>仅有内部测试数据</td>
        <td>有小规模外部验证</td>
        <td>多中心RCT或大规模RWD验证</td>
      </tr>
      <tr>
        <td><strong>技术成熟度</strong></td>
        <td>产品是否足够稳定？</td>
        <td>原型阶段，频繁Bug</td>
        <td>可用但需频繁维护</td>
        <td>成熟产品，已规模化部署</td>
      </tr>
      <tr>
        <td><strong>合规安全</strong></td>
        <td>是否符合监管要求？</td>
        <td>未获批，数据安全存疑</td>
        <td>已申请审批，基本合规</td>
        <td>已获NMPA/FDA批准，完善数据安全体系</td>
      </tr>
      <tr>
        <td><strong>组织适配</strong></td>
        <td>能否融入现有工作流？</td>
        <td>需彻底改变流程</td>
        <td>需适度调整</td>
        <td>无缝集成现有HIS/PACS</td>
      </tr>
    </table>
  </div>

  <div class="tip">
    <strong>&#x1F4A1; 使用建议：</strong>总分15分以下的项目建议暂缓引进；15-20分可进入小范围试点；20分以上可考虑规模化部署。但请注意——"合规安全"维度是一票否决项，即使总分很高，如果合规安全低于3分，仍应暂缓。
  </div>

  <h3 style="font-size:1rem;color:var(--navy);margin:2rem 0 1rem">B.2 AI供应商尽调清单</h3>
  <p style="margin-bottom:1rem">在与AI供应商接触时，以下15个问题可作为初步筛选工具：</p>

  <div class="grid-2">
    <div class="card" style="border-top:3px solid var(--blue)">
      <h3>&#x1F4CA; 数据与性能</h3>
      <p>1. 训练数据来源和规模是什么？是否包含中国人群数据？</p>
      <p>2. 有没有独立的第三方外部验证数据？（非自测数据）</p>
      <p>3. 在真实临床环境中（非实验室）的性能指标是多少？</p>
      <p>4. 模型多久更新一次？更新后是否重新验证？</p>
    </div>
    <div class="card" style="border-top:3px solid var(--green)">
      <h3>&#x2696;&#xFE0F; 合规与安全</h3>
      <p>5. 是否获得NMPA三类医疗器械注册证？如未获得，预计时间表？</p>
      <p>6. 数据存储架构是什么？是否支持本地化部署？</p>
      <p>7. 是否通过等保三级或ISO 27001认证？</p>
      <p>8. 发生AI误判导致不良事件时，责任如何界定？</p>
    </div>
    <div class="card" style="border-top:3px solid var(--orange)">
      <h3>&#x1F4B0; 商业与服务</h3>
      <p>9. 全生命周期成本是多少？（含采购、实施、培训、维护、升级）</p>
      <p>10. 是否提供ROI量化分析？预期回报周期？</p>
      <p>11. 实施团队规模和经验如何？是否有同类型医院的成功案例？</p>
      <p>12. 合同期限内的SLA（服务等级协议）条款是什么？</p>
    </div>
    <div class="card" style="border-top:3px solid var(--purple)">
      <h3>&#x1F517; 集成与适配</h3>
      <p>13. 是否支持HL7 FHIR / DICOM等标准协议？与我院HIS/PACS/LIS的对接方案是什么？</p>
      <p>14. 部署所需的IT基础设施要求（服务器、GPU、网络带宽）？</p>
      <p>15. 一线医护人员的培训方案和周期？是否提供持续的用户支持？</p>
    </div>
  </div>

  <!-- C. AI医疗术语表 -->
  <div class="section-title">C. AI医疗术语表（管理者速查）</div>

  <div class="table-wrap">
    <table>
      <tr><th>术语</th><th>英文全称</th><th>一句话解释</th><th>管理者需知</th></tr>
      <tr>
        <td><strong>AUC</strong></td>
        <td>Area Under the Curve</td>
        <td>AI分类性能的综合指标，范围0-1，越接近1越好</td>
        <td>AUC &gt;0.9算"优秀"，但要追问"在什么数据集上测的"</td>
      </tr>
      <tr>
        <td><strong>灵敏度</strong></td>
        <td>Sensitivity / Recall</td>
        <td>"真正有病的人，AI能发现多少"</td>
        <td>筛查场景重灵敏度（不漏诊），诊断场景需平衡特异度</td>
      </tr>
      <tr>
        <td><strong>特异度</strong></td>
        <td>Specificity</td>
        <td>"真正没病的人，AI能正确排除多少"</td>
        <td>特异度低=假阳性多=过度检查=浪费资源+患者焦虑</td>
      </tr>
      <tr>
        <td><strong>F1 Score</strong></td>
        <td>F1 Score</td>
        <td>灵敏度和精确率的调和平均数</td>
        <td>单一综合指标，适合类别不平衡的医疗数据评估</td>
      </tr>
      <tr>
        <td><strong>RWD / RWE</strong></td>
        <td>Real-World Data / Evidence</td>
        <td>来自真实临床环境（非实验室）的数据和证据</td>
        <td>要求供应商提供RWE而非仅实验室数据，是管理者最重要的谈判武器</td>
      </tr>
      <tr>
        <td><strong>NMPA</strong></td>
        <td>国家药品监督管理局</td>
        <td>中国医疗器械（含AI）的审批监管机构</td>
        <td>三类医疗器械注册证是AI医疗产品合法使用的前提</td>
      </tr>
      <tr>
        <td><strong>SaMD</strong></td>
        <td>Software as a Medical Device</td>
        <td>作为医疗器械的软件（含AI诊断软件）</td>
        <td>FDA/NMPA对SaMD有专门监管框架，区别于一般软件</td>
      </tr>
      <tr>
        <td><strong>LLM</strong></td>
        <td>Large Language Model</td>
        <td>大语言模型（如GPT-4、Claude）</td>
        <td>LLM在医疗中的"幻觉"风险是管理者必须关注的安全问题</td>
      </tr>
      <tr>
        <td><strong>RLHF</strong></td>
        <td>Reinforcement Learning from Human Feedback</td>
        <td>通过人类反馈训练AI对齐人类价值观的方法</td>
        <td>RLHF使AI"更安全"但不保证"100%安全"</td>
      </tr>
      <tr>
        <td><strong>Transformer</strong></td>
        <td>Transformer Architecture</td>
        <td>2017年Google提出的神经网络架构，GPT/BERT的基础</td>
        <td>不需要理解原理，但要知道它是当前所有大模型的技术底座</td>
      </tr>
      <tr>
        <td><strong>FHIR</strong></td>
        <td>Fast Healthcare Interoperability Resources</td>
        <td>医疗数据互操作标准（HL7国际制定）</td>
        <td>支持FHIR的AI产品集成成本更低、互操作性更好</td>
      </tr>
      <tr>
        <td><strong>DICOM</strong></td>
        <td>Digital Imaging and Communications in Medicine</td>
        <td>医学影像的国际标准格式</td>
        <td>影像AI产品必须支持DICOM标准才能对接PACS系统</td>
      </tr>
      <tr>
        <td><strong>DRG / DIP</strong></td>
        <td>Diagnosis Related Groups / Diagnosis-Intervention Packet</td>
        <td>按病种/按疗效付费的医保支付方式</td>
        <td>AI可助力DRG/DIP精准成本控制，是医院AI投资回报的重要来源</td>
      </tr>
      <tr>
        <td><strong>Federated Learning</strong></td>
        <td>联邦学习</td>
        <td>数据不出院，仅共享模型参数的隐私保护AI训练方法</td>
        <td>解决"医疗数据不能出院"与"AI需要大规模数据"的矛盾</td>
      </tr>
      <tr>
        <td><strong>Explainable AI (XAI)</strong></td>
        <td>可解释人工智能</td>
        <td>能够解释AI决策过程的技术方法</td>
        <td>FDA/NMPA对高风险AI正在提高可解释性要求，影响产品选型</td>
      </tr>
      <tr>
        <td><strong>AI幻觉</strong></td>
        <td>AI Hallucination</td>
        <td>AI自信地生成看似合理但实际错误的信息</td>
        <td>这是LLM用于医疗场景的最大安全风险，必须有人类审核环节</td>
      </tr>
    </table>
  </div>

  <!-- D. 核心参考文献 -->
  <div class="section-title">D. 核心参考文献</div>
  <p style="margin-bottom:1rem">以下按主题分类列出本课程引用的核心文献，供延伸阅读：</p>

  <div class="grid-2">
    <div class="card">
      <h3>&#x1F4D6; AI基础与历史</h3>
      <p style="font-size:.82rem;line-height:2">
        &bull; LeCun, Bengio & Hinton. "Deep Learning." <em>Nature</em>, 2015.<br>
        &bull; Vaswani et al. "Attention Is All You Need." <em>NeurIPS</em>, 2017.<br>
        &bull; Brown et al. "Language Models are Few-Shot Learners (GPT-3)." <em>NeurIPS</em>, 2020.<br>
        &bull; Jumper et al. "Highly accurate protein structure prediction with AlphaFold." <em>Nature</em>, 2021.<br>
        &bull; Devlin et al. "BERT: Pre-training of Deep Bidirectional Transformers." <em>NAACL</em>, 2019.<br>
        &bull; Silver et al. "Mastering the game of Go with deep neural networks." <em>Nature</em>, 2016.
      </p>
    </div>
    <div class="card">
      <h3>&#x1F3E5; AI医疗应用</h3>
      <p style="font-size:.82rem;line-height:2">
        &bull; McKinney et al. "International evaluation of an AI system for breast cancer screening." <em>Nature</em>, 2020.<br>
        &bull; De Fauw et al. "Clinically applicable deep learning for diagnosis of retinal disease." <em>Nature Medicine</em>, 2018.<br>
        &bull; Attia et al. "An artificial intelligence-enabled ECG algorithm." <em>Nature Medicine</em>, 2019.<br>
        &bull; Esteva et al. "Dermatologist-level classification of skin cancer." <em>Nature</em>, 2017.<br>
        &bull; Liang et al. "Evaluation and accurate diagnoses of pediatric diseases using AI." <em>Nature Medicine</em>, 2019.<br>
        &bull; Morey et al. "Real-World Experience with AI-Powered Stroke Triage." <em>Stroke</em>, 2021.
      </p>
    </div>
    <div class="card">
      <h3>&#x1F4CA; 行业报告</h3>
      <p style="font-size:.82rem;line-height:2">
        &bull; McKinsey Global Institute. "The Economic Potential of Generative AI." 2023.<br>
        &bull; PwC Health Research Institute. "AI in Healthcare 2030." 2023.<br>
        &bull; Deloitte Insights. "2024 Global Health Care Sector Outlook." 2024.<br>
        &bull; Gartner. "Hype Cycle for Healthcare Technology 2024."<br>
        &bull; BCG. "AI in Healthcare: The Hope, The Hype, The Promise." 2023.<br>
        &bull; &#x827E;&#x745E;&#x54A8;&#x8BE2;. &#x300A;&#x4E2D;&#x56FD;AI&#x533B;&#x7597;&#x884C;&#x4E1A;&#x7814;&#x7A76;&#x62A5;&#x544A;&#x300B;. 2023.
      </p>
    </div>
    <div class="card">
      <h3>&#x2696;&#xFE0F; &#x4F26;&#x7406;&#x4E0E;&#x76D1;&#x7BA1;</h3>
      <p style="font-size:.82rem;line-height:2">
        &bull; Obermeyer et al. "Dissecting racial bias in an algorithm." <em>Science</em>, 2019.<br>
        &bull; Kung et al. "Performance of ChatGPT on USMLE." <em>PLOS Digital Health</em>, 2023.<br>
        &bull; EU AI Act. European Parliament and Council. 2024.<br>
        &bull; FDA. "Predetermined Change Control Plans for ML-Based SaMD." 2023.<br>
        &bull; Ross & Swetlitz. "IBM&#x2019;s Watson supercomputer recommended &#x2018;unsafe and incorrect&#x2019; treatments." <em>STAT News</em>, 2017.<br>
        &bull; &#x56FD;&#x5BB6;&#x836F;&#x54C1;&#x76D1;&#x7763;&#x7BA1;&#x7406;&#x5C40;. &#x300A;&#x4EBA;&#x5DE5;&#x667A;&#x80FD;&#x533B;&#x7597;&#x5668;&#x68B0;&#x6CE8;&#x518C;&#x5BA1;&#x67E5;&#x6307;&#x5BFC;&#x539F;&#x5219;&#x300B;. 2022.
      </p>
    </div>
  </div>

  <!-- E. 课后反思与自评 -->
  <div class="section-title">E. &#x8BFE;&#x540E;&#x53CD;&#x601D;&#x4E0E;&#x81EA;&#x8BC4;</div>

  <p style="margin-bottom:1rem">&#x5B8C;&#x6210;&#x516D;&#x7AE0;&#x5B66;&#x4E60;&#x540E;&#xFF0C;&#x8BF7;&#x7528;10&#x5206;&#x949F;&#x5B8C;&#x6210;&#x4EE5;&#x4E0B;&#x81EA;&#x8BC4;&#xFF0C;&#x8BC6;&#x522B;&#x4F60;&#x7684;&#x4F18;&#x52BF;&#x9886;&#x57DF;&#x548C;&#x9700;&#x8981;&#x8FDB;&#x4E00;&#x6B65;&#x5B66;&#x4E60;&#x7684;&#x65B9;&#x5411;&#xFF1A;</p>

  <div class="table-wrap">
    <table>
      <tr><th>&#x80FD;&#x529B;&#x7EF4;&#x5EA6;</th><th>&#x81EA;&#x8BC4;&#x95EE;&#x9898;</th><th>1&#x2B50;</th><th>3&#x2B50;</th><th>5&#x2B50;</th></tr>
      <tr>
        <td><strong>AI&#x57FA;&#x7840;&#x8BA4;&#x77E5;</strong></td>
        <td>&#x6211;&#x80FD;&#x5426;&#x7528;&#x81EA;&#x5DF1;&#x7684;&#x8BDD;&#x89E3;&#x91CA;ML/DL/LLM&#x7684;&#x533A;&#x522B;&#xFF1F;</td>
        <td>&#x5B8C;&#x5168;&#x4E0D;&#x61C2;</td>
        <td>&#x5927;&#x81F4;&#x7406;&#x89E3;</td>
        <td>&#x80FD;&#x6E05;&#x6670;&#x89E3;&#x91CA;&#x7ED9;&#x540C;&#x4E8B;</td>
      </tr>
      <tr>
        <td><strong>&#x5E94;&#x7528;&#x573A;&#x666F;</strong></td>
        <td>&#x6211;&#x80FD;&#x5426;&#x8BF4;&#x51FA;AI&#x533B;&#x7597;&#x516D;&#x5927;&#x573A;&#x666F;&#x7684;&#x73B0;&#x72B6;&#x548C;&#x4EE3;&#x8868;&#x4F01;&#x4E1A;&#xFF1F;</td>
        <td>&#x53EA;&#x77E5;&#x9053;&#x201C;AI&#x770B;&#x7247;&#x201D;</td>
        <td>&#x80FD;&#x8BF4;3-4&#x4E2A;&#x573A;&#x666F;</td>
        <td>&#x80FD;&#x7CFB;&#x7EDF;&#x6027;&#x5206;&#x6790;6&#x4E2A;&#x573A;&#x666F;</td>
      </tr>
      <tr>
        <td><strong>&#x4F9B;&#x5E94;&#x5546;&#x8BC4;&#x4F30;</strong></td>
        <td>&#x5982;&#x679C;&#x4F9B;&#x5E94;&#x5546;&#x8BF4;&#x201C;&#x51C6;&#x786E;&#x738798%&#x201D;&#xFF0C;&#x6211;&#x4F1A;&#x95EE;&#x54EA;5&#x4E2A;&#x95EE;&#x9898;&#xFF1F;</td>
        <td>&#x4E0D;&#x77E5;&#x9053;&#x95EE;&#x4EC0;&#x4E48;</td>
        <td>&#x80FD;&#x95EE;2-3&#x4E2A;&#x5173;&#x952E;&#x95EE;&#x9898;</td>
        <td>&#x80FD;&#x7CFB;&#x7EDF;&#x6027;&#x5C3D;&#x8C03;</td>
      </tr>
      <tr>
        <td><strong>&#x98CE;&#x9669;&#x610F;&#x8BC6;</strong></td>
        <td>&#x6211;&#x80FD;&#x5426;&#x8BF4;&#x51FA;AI&#x533B;&#x7597;&#x7684;8&#x5927;&#x98CE;&#x9669;&#x53CA;&#x5E94;&#x5BF9;&#x7B56;&#x7565;&#xFF1F;</td>
        <td>&#x53EA;&#x77E5;&#x9053;&#x201C;&#x6570;&#x636E;&#x5B89;&#x5168;&#x201D;</td>
        <td>&#x80FD;&#x8BF4;4-5&#x4E2A;&#x98CE;&#x9669;</td>
        <td>&#x80FD;&#x7CFB;&#x7EDF;&#x5206;&#x6790;8&#x5927;&#x6697;&#x7901;</td>
      </tr>
      <tr>
        <td><strong>&#x6218;&#x7565;&#x601D;&#x7EF4;</strong></td>
        <td>&#x6211;&#x80FD;&#x5426;&#x8D77;&#x8349;&#x4E00;&#x4EFD;&#x533B;&#x9662;AI&#x4E09;&#x5E74;&#x884C;&#x52A8;&#x8BA1;&#x5212;&#xFF1F;</td>
        <td>&#x4E0D;&#x77E5;&#x9053;&#x4ECE;&#x4F55;&#x5F00;&#x59CB;</td>
        <td>&#x6709;&#x5927;&#x81F4;&#x601D;&#x8DEF;</td>
        <td>&#x80FD;&#x5199;&#x51FA;&#x7CFB;&#x7EDF;&#x65B9;&#x6848;</td>
      </tr>
    </table>
  </div>

  <div class="insight">
    <p><strong>&#x1F4A1; &#x5B66;&#x4E60;&#x5EFA;&#x8BAE;&#xFF1A;</strong>&#x5982;&#x679C;&#x4F60;&#x7684;&#x5927;&#x591A;&#x6570;&#x81EA;&#x8BC4;&#x5728;3&#x661F;&#x53CA;&#x4EE5;&#x4E0A;&#xFF0C;&#x8BF4;&#x660E;&#x672C;&#x8BFE;&#x7A0B;&#x7684;&#x6838;&#x5FC3;&#x76EE;&#x6807;&#x5DF2;&#x8FBE;&#x6210;&#x3002;&#x5982;&#x679C;&#x67D0;&#x4E9B;&#x7EF4;&#x5EA6;&#x4ECD;&#x5728;1-2&#x661F;&#xFF0C;&#x5EFA;&#x8BAE;&#x56DE;&#x987E;&#x5BF9;&#x5E94;&#x7AE0;&#x8282;&#x5E76;&#x53C2;&#x8003;&#x9644;&#x5F55;D&#x7684;&#x6587;&#x732E;&#x6DF1;&#x5165;&#x5B66;&#x4E60;&#x3002;&#x4E0B;&#x4E00;&#x6B65;&#x884C;&#x52A8;&#xFF1A;&#x5C1D;&#x8BD5;&#x4E0B;&#x8F7D;&#x7CD6;&#x5C0F;&#x667A;&#xFF0C;&#x4EB2;&#x81EA;&#x4F53;&#x9A8C;&#xFF0C;&#x5E76;&#x5C1D;&#x8BD5;&#x7528;Claude Code&#x63CF;&#x8FF0;&#x4F60;&#x719F;&#x6089;&#x7684;&#x4E00;&#x4E2A;&#x533B;&#x7597;&#x7BA1;&#x7406;&#x75DB;&#x70B9;&#x3002;</p>
  </div>

  <!-- F. 如何体验糖小智 -->
  <div class="section-title">F. &#x5982;&#x4F55;&#x4F53;&#x9A8C;&#x7CD6;&#x5C0F;&#x667A;</div>

  <div class="case-box">
    <div class="case-title">&#x1F4BB; &#x4E09;&#x6B65;&#x5F00;&#x59CB;&#x4F53;&#x9A8C;</div>
    <p><strong>Step 1&#xFF1A;</strong>&#x4E0B;&#x8F7D; diabetes_agent &#x6587;&#x4EF6;&#x5939;&#xFF08;&#x8BFE;&#x7A0B;&#x8001;&#x5E08;&#x63D0;&#x4F9B;&#xFF09;</p>
    <p><strong>Step 2&#xFF1A;</strong>&#x53CC;&#x51FB;&#x300C;&#x5B89;&#x88C5;&#x7CD6;&#x5C0F;&#x667A;.bat&#x300D;&#x5B8C;&#x6210;&#x9996;&#x6B21;&#x914D;&#x7F6E;</p>
    <p><strong>Step 3&#xFF1A;</strong>&#x5728;&#x300C;&#x8BBE;&#x7F6E;&#x300D;&#x586B;&#x5165; DeepSeek API Key&#xFF0C;&#x5F00;&#x59CB;&#x5BF9;&#x8BDD;</p>
    <p style="margin-top:.5rem;color:var(--gray);font-size:.85rem">&#x8BF4;&#x660E;&#xFF1A;&#x7CD6;&#x5C0F;&#x667A;&#x6240;&#x6709;&#x6570;&#x636E;100%&#x5B58;&#x50A8;&#x5728;&#x672C;&#x5730;&#xFF0C;&#x4E0D;&#x4F1A;&#x4E0A;&#x4F20;&#x4EFB;&#x4F55;&#x670D;&#x52A1;&#x5668;&#x3002;28&#x5929;&#x6A21;&#x62DF;&#x6570;&#x636E;&#x5DF2;&#x5185;&#x7F6E;&#xFF0C;&#x65E0;&#x9700;&#x771F;&#x5B9E;&#x60A3;&#x8005;&#x6570;&#x636E;&#x5373;&#x53EF;&#x4F53;&#x9A8C;&#x5168;&#x90E8;&#x529F;&#x80FD;&#x3002;</p>
  </div>

  <div style="text-align:center;margin:3rem 0 1rem;font-size:1.3rem;font-weight:800;color:var(--navy)">
    &#x4E0B;&#x4E00;&#x4E2A;&#x7528;AI&#x9020;&#x51FA;&#x533B;&#x7597;&#x5DE5;&#x5177;&#x7684;&#x4EBA;&#xFF0C;&#x53EF;&#x4EE5;&#x662F;&#x4F60;&#x3002;
  </div>
  <p style="text-align:center;color:var(--gray);font-size:.95rem;margin-bottom:2rem">&#x4E0D;&#x9700;&#x8981;&#x4F1A;&#x5199;&#x4EE3;&#x7801;&#xFF0C;&#x53EA;&#x9700;&#x8981;&#x6E05;&#x695A;&#x5730;&#x77E5;&#x9053;&#x2014;&#x2014;&#x4F60;&#x60F3;&#x89E3;&#x51B3;&#x4EC0;&#x4E48;&#x95EE;&#x9898;&#x3002;</p>
</section>
"""

with open(r"C:\Users\ROG\diabetes_agent\build_parts\supplement.html", "w", encoding="utf-8") as f:
    f.write(SUPP)
print("supplement.html OK", len(SUPP.encode('utf-8')))
