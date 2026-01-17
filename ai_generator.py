"""
AI辅助课程开发模块
基于 LB/T 094—2024 规范，使用AI生成课程设计和手册内容
"""

from typing import Dict, List, Optional
from models import (
    CourseDesign, CourseTarget, CourseResource, ImplementationStep,
    LineDesign, LineElement, ScheduleItem,
    GuideManual, StudyManual, ProductManual, WorkManual,
    AgeGroup
)


class AICourseGenerator:
    """AI课程生成器"""
    
    @staticmethod
    def generate_course_prompt(theme: str, age_group: AgeGroup, duration: str, location: str) -> str:
        """生成课程设计的AI提示词"""
        prompt = f"""
请根据《研学旅游课程与线路设计指南》（LB/T 094—2024）规范，为以下研学主题设计课程：

主题：{theme}
适宜年龄段：{age_group.value}
课程时长：{duration}
授课地点：{location}

请按照以下结构生成课程设计：

1. 课程名称：反映课程内容和特色，表述简洁明了，具有吸引力

2. 课程目标（按照以下格式）：
   - 通过...（方式/活动）
   - 了解/掌握/学习...（内容/技能/知识）
   - 设计/实施/参与...（计划/活动/劳动）
   - 培养/提升/增强...（意识/能力/品质）

3. 课程资源：
   - 关联学科
   - 知识链接（概念与术语解释、背景信息、应用场景）
   - 学习用具

4. 实施流程（包含以下环节）：
   - 导入：将课程内容与参与者生活、经历、知识背景相联系
   - 构建：介绍课程涉及的知识框架和技术方法
   - 体验：通过体验活动促进参与者对课程内容的理解与内化
   - 探究：激发参与者深入研究的兴趣
   - 分享：引导参与者分享体验过程中的所感、所思、所获
   - 评估：总结课程内容，搜集参与者反馈
   - 拓展：引导参与者对相关主题的探索

5. 安全提示：提出课程实施过程中可能存在的安全隐患及防护措施

6. 人员要求：指导人员专业背景要求，与参与者的数量配比

请确保课程设计符合以下原则：
- 教育性：注重知识传递与能力提升，培育社会主义核心价值观
- 实践性：注重研学活动的体验性
- 安全性：建立安全保障机制，安排安全教育环节
"""
        return prompt
    
    @staticmethod
    def generate_line_prompt(course_theme: str, destination: str, days: int, origin: str) -> str:
        """生成线路设计的AI提示词"""
        prompt = f"""
请根据《研学旅游课程与线路设计指南》（LB/T 094—2024）规范，为以下研学旅游设计线路：

主题：{course_theme}
目的地：{destination}
研学天数：{days}天
出发地：{origin}

请按照以下结构生成线路设计：

1. 产品名称：概括研学旅游目的地、研学主题、研学天数

2. 产品特色：突出产品的独特性和吸引力

3. 适宜对象：明确适宜的年龄段

4. 研学目标：综合运用知识与技能、解决真实问题、培养科学精神、提升社会认知

5. 课程安排：每日课程主题、内容、时长、地点

6. 行程安排：
   - 出发地、目的地、结束地
   - 各停留点之间的路程距离
   - 安排项目的时间节点、具体内容

7. 目的地介绍：历史、文化、地理等背景信息

8. 服务标准：
   - 工作人员的配比
   - 课程的数量
   - 交通工具的类别及等级
   - 住宿的地点、规格及等级
   - 餐饮的标准及包含次数

9. 产品价格及预订、退订方式

10. 产品的限制条件（如人数限制、有效时段等）

11. 安全防控措施：
    - 安全注意事项提醒
    - 未成年人的监护措施

请确保线路设计符合以下原则：
- 教育性：注重知识传递与能力提升
- 实践性：注重研学活动的体验性
- 安全性：建立安全保障机制
"""
        return prompt
    
    @staticmethod
    def generate_guide_manual_prompt(course_design: CourseDesign) -> str:
        """生成指导手册的AI提示词"""
        prompt = f"""
请根据《研学旅游课程与线路设计指南》（LB/T 094—2024）附录A，为以下课程设计指导手册：

课程名称：{course_design.name}
课程主题：{course_design.theme}
适宜年龄段：{course_design.age_group.value}
课程时长：{course_design.duration}
授课地点：{course_design.location}
适宜季节：{course_design.season}

请按照以下结构生成指导手册：

A.1 课程名称：反映课程内容和特色，表述简洁明了，具有吸引力

A.2 课程信息：
- 参与者适宜年龄段
- 课程时长
- 授课地点
- 适宜季节

A.3 人员要求：
- 研学旅游指导人员专业背景要求
- 与参与者的数量配比

A.4 课程目标：
按照以下格式设计：
a）通过...（方式/活动）：明确实施的具体手段或途径
b）了解/掌握/学习...（内容/技能/知识）：指出需要达到的认知或技能水平
c）设计/实施/参与...（计划/活动/劳动）：强调实际操作与参与
d）培养/提升/增强...（意识/能力/品质）：明确需要培养提升个人素质或能力

A.5 课程资源：
- 关联学科
- 知识链接（概念与术语解释、背景信息、应用场景）
- 学习用具

A.6 实施流程：
a）导入：将课程内容与参与者生活、经历、知识背景相联系，激发其兴趣
b）构建：介绍课程涉及的知识框架和技术方法，帮助参与者构建知识基础
c）体验：通过体验活动促进参与者对课程内容的理解与内化
d）探究：激发参与者深入研究的兴趣，培养其独立解决问题的能力
e）分享：引导参与者分享体验过程中的所感、所思、所获，呈现学习效果
f）评估：总结课程内容，搜集参与者对课程的反馈，检验课程目标的实现程度
g）拓展：引导参与者对相关主题的探索，促进知识应用与能力提升

A.7 安全提示：
提出课程实施过程中可能存在的安全隐患，并提出规范操作要求和防护措施
"""
        return prompt
    
    @staticmethod
    def generate_study_manual_prompt(line_name: str, destination: str, days: int) -> str:
        """生成研学手册的AI提示词"""
        prompt = f"""
请根据《研学旅游课程与线路设计指南》（LB/T 094—2024）附录B，为以下研学旅游设计研学手册：

研学旅游产品名称：{line_name}
目的地：{destination}
研学天数：{days}天

请按照以下结构生成研学手册：

B.1 封面：
突出主题，简洁美观，标明研学旅游产品名称、参与者姓名等信息

B.2 前言：
阐述研学旅游的目的，表达欢迎与期望，介绍研学旅游手册内容和使用方法等

B.3 行前准备：
B.3.1 行为规范：体现对参与者研学旅游活动行为的基本要求
B.3.2 安全教育：包含人身与财产的安全提示、相关法律法规和当地社会民俗等信息
B.3.3 物品清单：提醒参与者携带的必备物品名单（证件、学习用品、生活用品等）
B.3.4 联络信息：组织方相关信息、研学旅游指导人员姓名及联系方式等
B.3.5 行程安排：提供明确的时间规划和内容安排

B.4 学习材料：
B.4.1 目的地介绍：介绍目的地的历史、文化、地理等必要的背景信息
B.4.2 知识准备：推荐的读物或视频、行前任务等
B.4.3 研学任务：
    - 针对各研学旅游课程的学习记录
    - 与主题相关的探究性问题或研究性课题
    - 研学日志或感悟等

B.5 研学评价：
采用自我评价、小组评价、研学旅游指导人员评价等相结合的方式
- 从时间观念、纪律意识、学习态度、文明礼仪等方面进行评价
- 从团队合作、自我表达、过程投入、能力提升等方面进行评价
- 从研学成果的原创性、目标实现、形式特色等方面进行评价

B.6 拓展延伸：
结合研学旅游中的问题或现象进行后续研究与探索，包括查阅文献、实验验证、社会实践等形式
"""
        return prompt
    
    @staticmethod
    def generate_product_manual_prompt(line_design: LineDesign, unit_name: str) -> str:
        """生成产品说明书的AI提示词"""
        prompt = f"""
请根据《研学旅游课程与线路设计指南》（LB/T 094—2024）附录C，为以下研学旅游产品编制产品说明书：

单位名称：{unit_name}
产品名称：{line_design.name}
目的地：{line_design.destination}
研学天数：{line_design.duration if hasattr(line_design, 'duration') else '待定'}

请按照以下结构生成产品说明书：

C.1 单位信息：
- 单位全称
- 地址
- 联系电话
- 投诉电话

C.2 产品信息：
- 产品名称
- 产品特色
- 适宜对象
- 研学目标
- 课程安排
- 行程安排
- 目的地介绍
- 服务标准
- 产品价格及预订、退订方式
- 产品的限制条件（如人数限制、有效时段等）
- 安全防控措施等

C.3 产品名称：
概括研学旅游目的地、研学主题、研学天数
示例：齐鲁文化探秘行：孔子故里与泰山之巅研学七日行

C.4 行程信息：
- 出发地、目的地、结束地
- 行程中各停留点之间的路程距离
- 安排项目的时间节点、具体内容等

C.5 服务标准：
C.5.1 费用包含的项目和对应的标准等级：
    - 工作人员的配比
    - 课程的数量
    - 交通工具的类别及舱、座、铺等级
    - 住宿的地点、规格及等级
    - 餐饮的标准及包含次数
    - 签证、签注等的费用
C.5.2 费用不包含的项目：
    - 需要自行办理证件的费用
    - 发生的个人费用等

C.6 安全防控措施：
- 安全注意事项提醒
- 未成年人的监护措施等

C.7 产品说明书中的不确定因素：
- 具体的航班及火车信息
- 紧急情况的联系方式
- 目的地特别注意事项

C.8 表述要求：
- 使用便于理解的表述用语，避免使用易产生歧义和误解的用语
- 行程时间按24小时制发布，有时差的地区以当地时间为准
- 特别注意事项可采用醒目的方式（如字号加大、字体加粗等）明显标注
"""
        return prompt
    
    @staticmethod
    def generate_work_manual_prompt(line_design: LineDesign, staff_name: str) -> str:
        """生成工作手册的AI提示词"""
        prompt = f"""
请根据《研学旅游课程与线路设计指南》（LB/T 094—2024）附录D，为以下研学旅游团队编制工作手册：

研学旅游产品名称：{line_design.name}
使用者姓名：{staff_name}

请按照以下结构生成工作手册：

D.1 封面：
注明研学旅游产品名称、使用者姓名等信息

D.2 行程安排：
详细列出集合时间、地点，各段行程的交通方式，每日具体活动内容和时间安排等

D.3 服务标准：
与附录C中C.5相同

D.4 课程安排：
注明每个阶段的具体的课程名称、时长、地点、主要内容等

D.5 供应商信息：
注明课程、餐饮、住宿等单位名称、地址和联系方式，交通的联系人、联系方式、车牌号等

D.6 工作表单：
包含分车表（包含大巴、火车和飞机座位表）、分房表、分桌表等

D.7 人员信息：
提供各方工作人员的分工及联系方式；参与者名单和性别等信息

D.8 服务保障：
包含安全提醒、安全教育、应急预案、突发事件处理流程、医护救助、保险产品等信息
- 应急预案符合LB/T 028的要求
- 工作人员与参与者的配比、工作职责符合LB/T 054的要求

D.9 带队日志：
记录每日工作回顾、自查与反思，突发事件的应对、供应商评价等内容
"""
        return prompt


class CourseDesignAssistant:
    """课程设计助手"""
    
    def __init__(self):
        self.generator = AICourseGenerator()
    
    def design_course(self, theme: str, age_group: AgeGroup, duration: str, location: str) -> str:
        """设计课程"""
        prompt = self.generator.generate_course_prompt(theme, age_group, duration, location)
        return prompt
    
    def design_line(self, course_theme: str, destination: str, days: int, origin: str) -> str:
        """设计线路"""
        prompt = self.generator.generate_line_prompt(course_theme, destination, days, origin)
        return prompt
    
    def create_guide_manual(self, course_design: CourseDesign) -> str:
        """创建指导手册"""
        prompt = self.generator.generate_guide_manual_prompt(course_design)
        return prompt
    
    def create_study_manual(self, line_name: str, destination: str, days: int) -> str:
        """创建研学手册"""
        prompt = self.generator.generate_study_manual_prompt(line_name, destination, days)
        return prompt
    
    def create_product_manual(self, line_design: LineDesign, unit_name: str) -> str:
        """创建产品说明书"""
        prompt = self.generator.generate_product_manual_prompt(line_design, unit_name)
        return prompt
    
    def create_work_manual(self, line_design: LineDesign, staff_name: str) -> str:
        """创建工作手册"""
        prompt = self.generator.generate_work_manual_prompt(line_design, staff_name)
        return prompt
