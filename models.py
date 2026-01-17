"""
研学旅游课程与线路设计系统 - 核心数据模型
基于 LB/T 094—2024 规范
"""

from dataclasses import dataclass, field
from typing import List, Optional, Dict
from enum import Enum


class AgeGroup(str, Enum):
    """年龄段"""
    PRIMARY = "小学"
    JUNIOR = "初中"
    SENIOR = "高中"
    UNIVERSITY = "大学"
    ADULT = "成人"


class DesignPrinciple(str, Enum):
    """设计原则"""
    EDUCATIONAL = "教育性"
    PRACTICAL = "实践性"
    SAFETY = "安全性"


@dataclass
class CourseTarget:
    """课程目标"""
    method: str  # 方式/活动
    content: str  # 内容/技能/知识
    activity: str  # 计划/活动/劳动
    ability: str  # 意识/能力/品质


@dataclass
class CourseResource:
    """课程资源"""
    subjects: List[str]  # 关联学科
    knowledge_links: Dict[str, str]  # 知识链接（概念、背景、应用）
    tools: List[str]  # 学习用具


@dataclass
class ImplementationStep:
    """实施流程步骤"""
    name: str  # 导入、构建、体验、探究、分享、评估、拓展
    content: str  # 具体内容
    duration: Optional[str] = None


@dataclass
class CourseDesign:
    """课程设计"""
    name: str  # 课程名称
    theme: str  # 主题
    age_group: AgeGroup  # 适宜年龄段
    duration: str  # 课程时长
    location: str  # 授课地点
    season: str  # 适宜季节
    
    targets: List[CourseTarget]  # 课程目标
    resources: CourseResource  # 课程资源
    implementation_steps: List[ImplementationStep]  # 实施流程
    safety_tips: List[str]  # 安全提示
    
    guide_requirements: str  # 指导人员要求
    participant_ratio: str  # 人员配比


@dataclass
class LineElement:
    """线路要素"""
    course: CourseDesign  # 研学旅游课程
    accommodation: Dict[str, str]  # 住宿信息
    transportation: Dict[str, str]  # 交通信息
    dining: Dict[str, str]  # 餐饮信息


@dataclass
class ScheduleItem:
    """行程安排项"""
    time: str  # 时间
    location: str  # 地点
    activity: str  # 活动
    transportation: Optional[str] = None  # 交通方式
    distance: Optional[str] = None  # 距离


@dataclass
class LineDesign:
    """线路设计"""
    name: str  # 产品名称
    destination: str  # 目的地
    origin: str  # 出发地
    end_location: str  # 结束地
    
    elements: LineElement  # 线路要素
    schedule: List[ScheduleItem]  # 行程安排
    
    price: str  # 产品价格
    booking_info: str  # 预订方式
    cancellation_policy: str  # 退订方式
    restrictions: List[str]  # 限制条件
    
    safety_measures: List[str]  # 安全防控措施


@dataclass
class Participant:
    """参与者信息"""
    name: str
    gender: str
    contact: Optional[str] = None


@dataclass
class Staff:
    """工作人员信息"""
    name: str
    role: str
    contact: str
    responsibilities: List[str]


@dataclass
class Supplier:
    """供应商信息"""
    name: str
    type: str  # 课程、餐饮、住宿、交通
    address: str
    contact: str


@dataclass
class WorkSheet:
    """工作表单"""
    type: str  # 分车表、分房表、分桌表
    content: Dict[str, List[str]]


@dataclass
class GuideManual:
    """指导手册（附录A）"""
    course: CourseDesign


@dataclass
class StudyManual:
    """研学手册（附录B）"""
    cover_info: Dict[str, str]  # 封面信息
    preface: str  # 前言
    behavior_rules: List[str]  # 行为规范
    safety_education: List[str]  # 安全教育
    packing_list: List[str]  # 物品清单
    contact_info: Dict[str, str]  # 联络信息
    destination_intro: str  # 目的地介绍
    knowledge_prep: List[str]  # 知识准备
    study_tasks: List[str]  # 研学任务
    evaluation_items: List[str]  # 评价项目
    extension_activities: List[str]  # 拓展延伸


@dataclass
class ProductManual:
    """产品说明书（附录C）"""
    unit_info: Dict[str, str]  # 单位信息
    line: LineDesign


@dataclass
class WorkManual:
    """工作手册（附录D）"""
    line: LineDesign
    staff: List[Staff]
    participants: List[Participant]
    suppliers: List[Supplier]
    worksheets: List[WorkSheet]
    emergency_plan: str  # 应急预案
    daily_log: Dict[str, str]  # 带队日志
