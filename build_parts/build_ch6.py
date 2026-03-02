# -*- coding: utf-8 -*-
"""CH6: 暗礁——AI医疗的挑战与风险"""

CH6 = """
<!-- ═══════════════════════ CH6 ═══════════════════════ -->
<div class="full-bg">
<div class="inner">
<section id="ch6" style="max-width:100%;padding:4rem 0">
  <div class="ch-label">Chapter 06</div>
  <h2 class="ch-title">暗礁：AI医疗的挑战与风险</h2>
  <p class="ch-sub">没有一项技术革命是没有代价的。理解暗礁，才能真正驾驭AI医疗的浪潮</p>
  <div class="divider"></div>

  <!-- 6.1 警示录 -->
  <div class="section-title">6.1 警示录：IBM Watson for Oncology的兴衰</div>

  <p style="margin-bottom:1rem">在讨论AI医疗的挑战之前，我们必须先回顾一个至今仍是AI医疗史上最重要的警示案例——IBM Watson for Oncology。这不是一个小公司的失败实验，而是全球最大科技公司之一斥资数十亿美元、历时近十年的旗舰项目的崩塌。每一位考虑在机构中部署AI的管理者，都应该深刻理解这个案例。</p>

  <div class="warn-box">
    <div class="wb-title">&#x1F6A8; IBM Watson for Oncology：从神坛到陨落</div>

    <p><strong>&#x1F4E3; 2013-2015：宣传期 —— "与世界顶级肿瘤学家相当"</strong></p>
    <p>2013年，IBM宣布Watson将彻底改变癌症治疗。其核心宣传是：Watson通过阅读数百万篇医学文献和数十万份病例，能够为肿瘤患者提供"与世界顶级肿瘤学家相当"的治疗建议。IBM与全球多家顶级医疗机构签约：MD Anderson Cancer Center（$6200万合同）、Memorial Sloan Kettering Cancer Center（MSKCC）、Cleveland Clinic等。IBM CEO Ginni Rometty在多个公开场合宣称Watson将"消灭癌症"。</p>

    <p style="margin-top:.8rem"><strong>&#x1F4C9; 2017-2018：崩塌期 —— "不安全或不正确"的建议</strong></p>
    <p>2017年，STAT News的调查性报道首次揭露了Watson for Oncology的问题：在多家医院的实际使用中，Watson的治疗建议与当地肿瘤科医生的符合率远低于宣传水平。2018年，一份泄露的IBM内部报告被曝光，其中明确记录了Watson给出的"不安全或不正确"的治疗建议案例——包括对已有严重出血症状的癌症患者建议使用可能加剧出血的化疗方案。</p>

    <p style="margin-top:.8rem"><strong>&#x1F50D; 核心问题一：训练数据来自单一机构</strong></p>
    <p>Watson for Oncology的训练数据主要来自Memorial Sloan Kettering Cancer Center（MSKCC）的治疗方案和少数MSKCC肿瘤科医生的个人偏好。这意味着Watson本质上学习的是"MSKCC（一家美国东海岸顶级癌症中心）的特定肿瘤科医生在特定时期的治疗偏好"，而非"全球通用的最佳治疗方案"。当它被部署到东南亚、中国、韩国等地时，其建议与当地指南、用药习惯、药物可及性严重脱节。</p>

    <p style="margin-top:.8rem"><strong>&#x1F50D; 核心问题二：宣传准确率 &#x2260; 临床实用性</strong></p>
    <p>IBM宣传Watson的"符合率"时，使用的是一个精心定义的指标——"Watson的建议是否出现在MSKCC的专家建议列表中"。但这个指标完全回避了核心问题：Watson排在第一位的建议是否是最优建议？Watson是否漏掉了更好的选项？Watson的建议是否考虑了个体患者的具体情况（合并症、经济状况、偏好）？答案是：没有。</p>

    <p style="margin-top:.8rem"><strong>&#x1F6D1; 结局：多家机构终止合同</strong></p>
    <p>MD Anderson在耗资6200万美元后终止了与IBM的合同（IBM同期在Watson Health上的总投资超过40亿美元）。韩国高丽大学医学中心、荷兰Erasmus MC等多家机构相继停止使用。2022年，IBM正式将Watson Health剥离出售给私募基金Francisco Partners。</p>

    <p style="margin-top:.8rem;padding:.8rem;background:rgba(194,65,12,.08);border-radius:8px"><strong>&#x26A1; 五大核心教训（每位管理者必知）：</strong></p>
    <ul style="font-size:.86rem;color:#78350f;padding-left:1.2rem;margin-top:.4rem">
      <li><strong>宣传准确率 &#x2260; 临床实用性：</strong>永远追问"准确率是怎么定义的？在什么数据集上测的？与我们的临床场景匹配吗？"</li>
      <li><strong>单一数据 &#x2260; 全球适用：</strong>在一家顶级机构训练的模型，不代表能在你的机构正常工作。要求供应商提供多中心验证数据。</li>
      <li><strong>技术品牌 &#x2260; 产品可靠性：</strong>IBM是全球最知名的科技品牌之一，但品牌光环不能替代严谨的产品评估。</li>
      <li><strong>专家系统 &#x2260; 临床智慧：</strong>将少数专家的个人偏好编码到AI中，不等于捕获了临床智慧的全部。</li>
      <li><strong>规模投入 &#x2260; 成功保证：</strong>IBM在Watson Health上投入超过40亿美元仍然失败——AI项目的成败取决于方向和方法，而非预算规模。</li>
    </ul>
  </div>

  <span class="cite">来源：STAT News, "IBM pitched its Watson supercomputer as a revolution in cancer care. It's nowhere close", 2017; IEEE Spectrum, "How IBM Watson Overpromised and Underdelivered on AI Health Care", 2019; Casey Ross & Ike Swetlitz, STAT News investigation, 2017-2018; IBM Annual Report 2018-2022</span>

  <!-- 6.2 八大暗礁 -->
  <div class="section-title">6.2 八大暗礁：AI医疗的结构性风险</div>

  <p style="margin-bottom:1rem">IBM Watson的失败不是个案——它反映了AI医疗领域的系统性风险。以下八大"暗礁"是每一位医疗管理者在推进AI项目时必须预见和应对的结构性挑战。</p>

  <div class="challenge-grid">
    <div class="challenge-card" style="border-left-color:var(--red)">
      <div class="ch-num">暗礁 01</div>
      <h4>&#x1F3AF; 算法偏差与公平性</h4>
      <p><strong>核心问题：</strong>AI模型会继承并放大训练数据中的偏差，导致对特定人群的系统性不公。</p>
      <p style="margin-top:.5rem"><strong>标志性案例：</strong>2019年，Science杂志发表的一项研究揭露了美国最大的医疗AI公司之一Optum（UnitedHealth旗下）的健康风险预测算法存在严重种族偏差。该算法使用"医疗支出"作为健康需求的代理指标——但由于美国黑人群体平均医疗支出低于白人（受经济、保险覆盖等社会结构性因素影响），算法系统性地低估了黑人患者的健康风险。结果：在同等健康状况下，黑人患者被转介到高风险管理项目的比例比白人低约50%。该算法影响了约<strong>2亿</strong>美国患者的医疗资源分配。</p>
      <p style="margin-top:.5rem"><strong>管理者行动：</strong>要求供应商提供算法公平性审计报告；在部署后监测AI决策在不同人群（性别、年龄、民族、社会经济状况）中的分布差异；建立"偏差响应机制"，一旦发现系统性偏差立即干预。</p>
      <span class="cite">来源：Obermeyer等, "Dissecting racial bias in an algorithm used to manage the health of populations", Science, 2019</span>
    </div>

    <div class="challenge-card" style="border-left-color:var(--purple)">
      <div class="ch-num">暗礁 02</div>
      <h4>&#x1F512; 数据隐私与安全</h4>
      <p><strong>核心问题：</strong>AI需要大量患者数据训练和运行，但医疗数据是最敏感的个人隐私之一。数据泄露的后果远比信用卡泄露严重——医疗记录不能"换一张卡"。</p>
      <p style="margin-top:.5rem"><strong>标志性案例：</strong>2023年，美国最大的医院运营集团HCA Healthcare遭遇严重数据泄露，约<strong>1,100万</strong>名患者的姓名、出生日期、联系方式和部分临床信息被黑客窃取并在暗网出售。这一事件不仅导致多起集体诉讼，更严重损害了患者对数字医疗的信任。在中国，《个人信息保护法》和《数据安全法》对医疗数据的收集、存储、传输和跨境流动设定了严格要求。</p>
      <p style="margin-top:.5rem"><strong>管理者行动：</strong>建立数据分级分类制度；AI系统部署前进行数据安全影响评估（DPIA）；优先选择支持本地化部署（而非云端处理）的AI方案；对AI供应商的数据使用协议进行法务审查；建立数据泄露应急响应预案。</p>
      <span class="cite">来源：HCA Healthcare公告, 2023; BleepingComputer报道, 2023;《中华人民共和国个人信息保护法》, 2021</span>
    </div>

    <div class="challenge-card" style="border-left-color:var(--blue)">
      <div class="ch-num">暗礁 03</div>
      <h4>&#x1F50D; 可解释性黑盒</h4>
      <p><strong>核心问题：</strong>深度学习和大语言模型的决策过程不透明——即使AI给出了正确的结论，也无法解释"为什么"。这在医疗场景中造成三重困境：临床医生无法验证AI的推理过程、患者无法理解AI对自己的判断、监管机构无法审查AI的决策逻辑。</p>
      <p style="margin-top:.5rem"><strong>监管要求：</strong>美国FDA在其AI/ML医疗器械审批框架中，已将可解释性纳入关键评审维度。对于高风险应用（如辅助癌症诊断），FDA要求产品提供"临床可理解的决策解释"——例如注意力热图（标注AI关注的影像区域）、置信度评分、关键特征排序等。欧盟《AI法案》更进一步，将"不可解释的高风险AI系统"列为潜在禁止范畴。</p>
      <p style="margin-top:.5rem"><strong>管理者行动：</strong>在AI产品选型中，将"可解释性功能"纳入必评项目；优先选择提供热力图、置信度评分等解释功能的产品；对临床团队进行"如何理解AI解释"的培训；定期审查AI决策的可解释性是否满足监管要求的演进。</p>
      <span class="cite">来源：FDA, "Artificial Intelligence/Machine Learning (AI/ML)-Based Software as a Medical Device Action Plan", 2021; EU AI Act, 2024</span>
    </div>

    <div class="challenge-card" style="border-left-color:var(--orange)">
      <div class="ch-num">暗礁 04</div>
      <h4>&#x2696;&#xFE0F; 责任归属模糊</h4>
      <p><strong>核心问题：</strong>当AI辅助做出的医疗决策导致不良后果时，谁来承担法律责任？是使用AI的医生？是AI产品的开发商？是部署AI的医院管理层？还是批准AI上市的监管机构？</p>
      <p style="margin-top:.5rem"><strong>法律真空：</strong>目前全球主要法域（包括中国、美国、欧盟）尚未建立专门针对AI医疗决策的责任分配框架。现有的医疗事故法律体系基于"医生-患者"的传统关系设计，无法有效处理"AI-医生-患者"三方关系中的责任边界。这意味着每一起涉及AI的医疗纠纷，都可能成为耗时耗力的开创性法律案件。</p>
      <p style="margin-top:.5rem"><strong>管理者行动：</strong>在引进AI产品前，与法务团队共同审查：AI产品的适应症范围、免责条款、数据权利归属、保险覆盖；制定内部规范明确"AI建议仅供参考，最终决策权在临床医生"；建议购买专门的AI相关医疗责任保险；保留完整的AI决策日志作为潜在法律证据。</p>
    </div>

    <div class="challenge-card" style="border-left-color:var(--amber)">
      <div class="ch-num">暗礁 05</div>
      <h4>&#x1F4C9; 过度依赖与去技能化</h4>
      <p><strong>核心问题：</strong>当AI持续提供高质量的辅助判断时，临床人员可能逐渐丧失独立判断能力——这在航空领域被称为"自动化偏差"（Automation Bias），在医学领域表现为"去技能化"（Deskilling）。</p>
      <p style="margin-top:.5rem"><strong>真实担忧：</strong>多位放射科主任和病理科主任反映，AI辅助阅片/阅病理后，住院医师的独立判读能力训练受到显著影响。"以前住院医要独立读200张片子才能上手，现在AI先给结论，他们只是在'验证'AI——而非'独立判断'"。长此以往，当AI系统宕机、出错或遇到AI从未见过的罕见情况时，年轻医生可能缺乏足够的独立判断能力来把关。</p>
      <p style="margin-top:.5rem"><strong>管理者行动：</strong>在AI部署的同时设计"去自动化训练"机制——定期安排临床人员在无AI辅助条件下进行独立判断练习；将"独立判读能力"纳入住院医师和主治医师的考核体系；确保AI系统的"回退方案"（当AI不可用时，临床流程如何运转）经过充分演练。</p>
    </div>

    <div class="challenge-card" style="border-left-color:var(--green)">
      <div class="ch-num">暗礁 06</div>
      <h4>&#x1F30D; 数字鸿沟加剧</h4>
      <p><strong>核心问题：</strong>AI医疗的红利正在加剧而非缩小医疗资源的不均等。顶级三甲医院拥有充足的IT基础设施、高质量的数据、专业的技术团队和充裕的预算来部署AI——而最需要AI帮助的基层医疗机构，恰恰在这些维度上最薄弱。</p>
      <p style="margin-top:.5rem"><strong>数据佐证：</strong>中国3.6万家基层卫生服务中心和3.5万家乡镇卫生院中，仅约15%部署了任何形式的AI辅助工具（艾瑞咨询2023）。即使在已部署AI的基层机构中，使用率也普遍偏低——核心原因是缺乏操作培训、IT支持不足、与现有系统集成困难。</p>
      <p style="margin-top:.5rem"><strong>管理者行动：</strong>如果你在医联体/医共体中工作，将AI能力的"向下赋能"纳入AI战略；推动轻量化、低依赖的AI方案向基层下沉；参与政策倡导，推动政府将AI基础设施纳入基层医疗投入。</p>
      <span class="cite">来源：艾瑞咨询,《2023年中国医疗AI行业研究报告》; 国家卫健委基层卫生健康司, 2024</span>
    </div>

    <div class="challenge-card" style="border-left-color:var(--teal)">
      <div class="ch-num">暗礁 07</div>
      <h4>&#x1F504; 监管滞后</h4>
      <p><strong>核心问题：</strong>AI技术的演进速度远超监管框架的更新速度。一个特别棘手的问题是"持续学习型AI"的监管——如果一个AI模型在部署后持续从新数据中学习并更新自身，那么它在获批时的性能表现就不再代表它当前的性能。监管机构审批的是"昨天的AI"，而用在患者身上的是"今天的AI"。</p>
      <p style="margin-top:.5rem"><strong>国际进展：</strong>美国FDA在2023年发布了"预确定变更控制计划"（PCCP）指南，允许AI产品在预先批准的参数范围内进行自主更新，而无需每次更新都重新申请审批。但PCCP的适用范围仍然有限，且对"变更控制"的定义尚不够精细。中国NMPA尚未出台类似的持续学习型AI监管指南。</p>
      <p style="margin-top:.5rem"><strong>管理者行动：</strong>了解你所部署的AI产品是否具有"持续学习"功能；如果是，确认供应商有完善的模型版本管理和回退机制；要求供应商在每次模型更新后提供性能变化报告；建立内部的AI性能持续监测机制（如定期抽检AI判断结果的准确性）。</p>
      <span class="cite">来源：FDA, "Marketing Submission Recommendations for a Predetermined Change Control Plan for AI/ML-Enabled Device Software Functions", 2023</span>
    </div>

    <div class="challenge-card" style="border-left-color:var(--sky)">
      <div class="ch-num">暗礁 08</div>
      <h4>&#x1F916; AI幻觉与虚假信息</h4>
      <p><strong>核心问题：</strong>大语言模型（LLM）有一个固有缺陷——"幻觉"（Hallucination），即以极高的置信度生成完全错误的信息。在一般场景中，AI幻觉可能只是"不准确"；在医疗场景中，AI幻觉可能致命。</p>
      <p style="margin-top:.5rem"><strong>具体表现：</strong>AI可能编造不存在的临床试验数据、虚构药物相互作用信息、生成错误的剂量建议、或引用根本不存在的医学文献（包括看似完整的作者、期刊名、年份和DOI——但论文不存在）。研究显示，即使是最先进的医疗专用LLM（如Med-PaLM 2），在开放域医学问答中仍有约5-8%的回答包含事实性错误。</p>
      <p style="margin-top:.5rem"><strong>管理者行动：</strong>严禁任何LLM在无人类审核的情况下直接对患者输出医疗建议；在LLM应用的所有输出界面明确标注"AI生成内容，请临床医生核实"；建立LLM输出的人工抽查机制（建议初期抽查率不低于20%）；选择具备"拒绝回答不确定问题"能力的LLM（如Claude在不确定时倾向于拒绝回答而非编造答案）。</p>
      <span class="cite">来源：Singhal等, "Large language models encode clinical knowledge", Nature, 2023; Nori等, "Capabilities of GPT-4 on Medical Challenge Problems", arXiv, 2023</span>
    </div>
  </div>

  <!-- 6.3 实施失败的真正原因 -->
  <div class="section-title">6.3 实施失败的真正原因</div>

  <p style="margin-bottom:1rem">前面我们讨论了AI技术本身的风险。但在现实中，AI医疗项目失败的根本原因往往不在技术层面，而在组织和管理层面。麦肯锡2023年的研究数据显示，AI项目失败的原因中，<strong>70%是管理和组织问题，而非技术问题</strong>。以下是导致AI医疗项目失败的四大非技术性原因：</p>

  <div class="grid-3">
    <div class="card" style="border-top:3px solid var(--red)">
      <h3>&#x1F4CB; 组织变革管理不到位（70%）</h3>
      <p><strong>表现：</strong>AI系统上线后，临床科室"不用"或"不愿用"。放射科医生觉得"AI在质疑我的判断"，护理团队觉得"又多了一个系统要学"，行政人员觉得"跟我无关"。</p>
      <p style="margin-top:.5rem"><strong>典型案例：</strong>某省级三甲医院投资800万部署AI临床决策支持系统（CDSS），半年后系统使用率仅12%。调查发现：一线医生认为系统弹窗过多干扰工作流、建议与科室实际用药习惯不符、且没有人对是否采纳AI建议进行考核或激励。系统成为"昂贵的摆设"。</p>
      <p style="margin-top:.5rem"><strong>根因：</strong>管理层将AI项目视为"IT项目"而非"组织变革项目"。只关注技术部署，忽略了工作流重设计、人员培训、激励机制调整和文化引导。</p>
      <span class="cite">来源：McKinsey & Company, "The State of AI in 2023", McKinsey Global Survey</span>
    </div>
    <div class="card" style="border-top:3px solid var(--orange)">
      <h3>&#x1F4BE; 数据质量不达标</h3>
      <p><strong>表现：</strong>AI系统上线后性能远低于供应商演示时的水平——不是因为AI不好，而是因为你的数据"喂不饱"AI。</p>
      <p style="margin-top:.5rem"><strong>典型案例：</strong>某医院部署AI病案编码系统，承诺自动编码准确率90%。实际运行后发现准确率仅65%。原因：医院的电子病历中，出院诊断的自由文本表述高度不统一（同一疾病有十几种表述方式）、合并诊断漏记率超30%、手术编码与实际操作不匹配。AI在"脏数据"上训练或运行，性能必然大打折扣。</p>
      <p style="margin-top:.5rem"><strong>根因：</strong>"数据治理"是AI项目的前置条件，而非附加步骤。很多机构在数据质量未达标的情况下急于上线AI系统，结果是AI放大了而非解决了数据问题。</p>
    </div>
    <div class="card" style="border-top:3px solid var(--purple)">
      <h3>&#x1F4A5; 期望值与现实脱节</h3>
      <p><strong>表现：</strong>管理层对AI抱有不切实际的期望——要么期望AI"一步到位"解决所有问题，要么期望部署后"立刻"看到ROI。当现实不符合预期时，迅速从"过度乐观"转为"彻底放弃"。</p>
      <p style="margin-top:.5rem"><strong>典型案例：</strong>某医院管理层看到AI影像辅助的行业报道后，期望部署后3个月内放射科效率提升50%、漏诊率下降80%。实际上，系统部署后第一个月因为磨合期效率反而下降了10%（医生需要适应新工作流），第三个月效率提升约15%，第六个月才达到30%。管理层在第二个月就开始质疑"是不是买错了"，差点终止项目。</p>
      <p style="margin-top:.5rem"><strong>根因：</strong>AI的价值曲线是"J型"而非"直线型"——部署初期有一个"磨合低谷"，需要3-6个月才能进入价值上升通道。管理者需要为这个"J型曲线"留足耐心和预算。</p>
    </div>
    <div class="card" style="border-top:3px solid var(--green)">
      <h3>&#x1F4B0; 缺乏持续投入</h3>
      <p><strong>表现：</strong>AI系统上线后，维护预算被大幅削减。模型不更新、数据接口不维护、人员培训停滞、性能监测缺失——系统逐渐"腐化"。</p>
      <p style="margin-top:.5rem"><strong>典型案例：</strong>某医院2021年部署的AI脓毒症预警系统在上线时AUC达到0.87（良好水平）。由于未持续更新训练数据、未根据临床反馈调整阈值、也未监测系统性能变化——两年后系统AUC下降至0.71（勉强可用），假阳性率飙升，临床团队开始系统性忽略AI预警。最终系统被静默弃用，但每年仍在支付维护费用。</p>
      <p style="margin-top:.5rem"><strong>根因：</strong>AI产品的维护成本通常占总成本的40-60%（包括数据更新、模型再训练、系统升级、人员培训等）。很多机构的预算规划只覆盖"采购和部署"，不覆盖"持续运营"。</p>
    </div>
  </div>

  <div class="insight">
    <p><strong>&#x1F4A1; 管理启示：</strong>AI项目成功的"冰山模型"——可见的技术部分（算法、模型、系统）只是冰山的10%。不可见的管理部分（变革管理、数据治理、期望管理、持续投入、人员培训、流程再设计、文化引导、绩效监测）才是决定成败的90%。管理者的核心价值恰恰在于管理这90%的"不可见部分"。</p>
  </div>

  <!-- 6.4 核心结论 -->
  <div class="section-title">6.4 核心结论</div>

  <div class="conclusion-card">
    <div class="c-title">&#x26A1; 核心结论：AI时代医疗管理者的差异化竞争力</div>
    <ul>
      <li>理解AI能力边界，不被宣传数字迷惑，要求真实世界验证数据（RWE）——追问"在多少家医院验证过？AUC是多少？假阳性率如何？与我们的患者群体匹配吗？"</li>
      <li>建立AI治理框架——成立AI治理委员会（含临床、IT、法务、伦理、患者代表），制定AI产品评估标准、部署流程、监测机制和退出机制</li>
      <li>推动组织AI能力建设——AI素养不是"IT部门的事"，而是全组织的基础能力。从院长到护士站，每个层级都需要理解AI能做什么、不能做什么</li>
      <li>数据质量优先——在考虑任何AI项目之前，先评估你的数据治理水平。数据是AI的"燃料"，低质量的数据只会产出低质量的AI结果</li>
      <li>拥抱效率但警惕人文侵蚀——AI节省的时间应该回归到更有温度的医疗服务中，而不是用来"压榨"更多产出。医疗的本质是人与人的连接</li>
      <li>区分"AI工具"与"AI战略"——采购一个AI产品是"工具"，设计AI如何融入组织的整体运营和文化是"战略"。工具容易复制，战略不可复制</li>
      <li>关注监管动态——AI医疗的监管框架正在快速演进，提前理解合规要求可以避免后期的被动调整和合规风险</li>
      <li>保持谦逊——AI领域的发展速度超出所有人的预期。承认"我不完全理解"不是弱点，而是正确决策的前提。保持学习、保持开放、保持质疑</li>
    </ul>
  </div>

  <!-- Discussion D -->
  <div class="discussion">
    <div class="disc-label">&#x1F4AC; 讨论 D &middot; 最终综合讨论 &middot; 30分钟</div>
    <div class="disc-q">综合六章内容：如果你将在5年内担任一家500床位医院的院长，你会制定怎样的"AI医疗三年行动规划"？</div>
    <div class="disc-sub">请各组制定一份完整的行动规划草案，需涵盖以下四个维度：<br>
    <strong>（1）优先落地场景：</strong>基于技术成熟度曲线和本院实际，选择3-5个优先部署的AI应用场景，并说明选择理由和预期ROI。<br>
    <strong>（2）风险防控机制：</strong>针对八大暗礁，设计至少3项具体的风险防控措施。如何避免重蹈IBM Watson的覆辙？<br>
    <strong>（3）组织能力建设：</strong>如何提升全组织的AI素养？需要设置哪些新岗位（如首席AI官CAIO）？如何改革绩效考核体系以激励AI采纳？<br>
    <strong>（4）成功KPI设定：</strong>用什么指标衡量AI战略的成功？请设定至少5个可量化的KPI（如AI辅助诊断覆盖率、临床团队AI培训完成率、AI系统使用率等）。</div>
    <div class="disc-points">
      <span>&#x1F3AF; 优先场景</span>
      <span>&#x1F6E1;&#xFE0F; 风险防控</span>
      <span>&#x1F3D7;&#xFE0F; 组织能力</span>
      <span>&#x1F4CA; KPI设定</span>
      <span>&#x1F4B0; 预算规划</span>
      <span>&#x1F4C5; 里程碑</span>
    </div>
  </div>

</section>
</div>
</div>
"""

with open(r"C:\Users\ROG\diabetes_agent\build_parts\ch6.html", "w", encoding="utf-8") as f:
    f.write(CH6)
print("ch6.html OK", len(CH6.encode('utf-8')))
