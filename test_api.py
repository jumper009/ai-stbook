"""
测试脚本 - 验证API功能
"""

import requests
import json

BASE_URL = "http://127.0.0.1:5000"

def test_generate_course():
    """测试课程设计生成"""
    print("测试课程设计生成...")
    url = f"{BASE_URL}/api/generate_course"
    data = {
        "theme": "清洁能源探索",
        "age_group": "SENIOR",
        "duration": "3天2夜",
        "location": "某新能源企业"
    }
    
    try:
        response = requests.post(url, json=data)
        result = response.json()
        
        if result.get('success'):
            print("✓ 课程设计生成成功")
            print(f"提示词长度: {len(result.get('prompt', ''))} 字符")
            return True
        else:
            print("✗ 课程设计生成失败")
            return False
    except Exception as e:
        print(f"✗ 请求失败: {e}")
        return False

def test_generate_line():
    """测试线路设计生成"""
    print("\n测试线路设计生成...")
    url = f"{BASE_URL}/api/generate_line"
    data = {
        "course_theme": "齐鲁文化探秘",
        "destination": "山东",
        "days": 7,
        "origin": "北京"
    }
    
    try:
        response = requests.post(url, json=data)
        result = response.json()
        
        if result.get('success'):
            print("✓ 线路设计生成成功")
            print(f"提示词长度: {len(result.get('prompt', ''))} 字符")
            return True
        else:
            print("✗ 线路设计生成失败")
            return False
    except Exception as e:
        print(f"✗ 请求失败: {e}")
        return False

def test_generate_guide_manual():
    """测试指导手册生成"""
    print("\n测试指导手册生成...")
    url = f"{BASE_URL}/api/generate_guide_manual"
    data = {
        "course_design": {
            "name": "清洁能源探索课程",
            "theme": "清洁能源",
            "age_group": "SENIOR",
            "duration": "3天2夜",
            "location": "某新能源企业",
            "season": "春秋两季",
            "guide_requirements": "具备相关专业背景",
            "participant_ratio": "1:20"
        }
    }
    
    try:
        response = requests.post(url, json=data)
        result = response.json()
        
        if result.get('success'):
            print("✓ 指导手册生成成功")
            print(f"提示词长度: {len(result.get('prompt', ''))} 字符")
            return True
        else:
            print("✗ 指导手册生成失败")
            return False
    except Exception as e:
        print(f"✗ 请求失败: {e}")
        return False

def test_generate_study_manual():
    """测试研学手册生成"""
    print("\n测试研学手册生成...")
    url = f"{BASE_URL}/api/generate_study_manual"
    data = {
        "line_name": "齐鲁文化探秘七日行",
        "destination": "山东",
        "days": 7
    }
    
    try:
        response = requests.post(url, json=data)
        result = response.json()
        
        if result.get('success'):
            print("✓ 研学手册生成成功")
            print(f"提示词长度: {len(result.get('prompt', ''))} 字符")
            return True
        else:
            print("✗ 研学手册生成失败")
            return False
    except Exception as e:
        print(f"✗ 请求失败: {e}")
        return False

def test_generate_product_manual():
    """测试产品说明书生成"""
    print("\n测试产品说明书生成...")
    url = f"{BASE_URL}/api/generate_product_manual"
    data = {
        "line_design": {
            "name": "齐鲁文化探秘七日行",
            "destination": "山东",
            "origin": "北京",
            "end_location": "北京",
            "price": "3980元/人",
            "booking_info": "提前7天预订",
            "cancellation_policy": "出发前3天可全额退款"
        },
        "unit_name": "某某旅行社"
    }
    
    try:
        response = requests.post(url, json=data)
        result = response.json()
        
        if result.get('success'):
            print("✓ 产品说明书生成成功")
            print(f"提示词长度: {len(result.get('prompt', ''))} 字符")
            return True
        else:
            print("✗ 产品说明书生成失败")
            return False
    except Exception as e:
        print(f"✗ 请求失败: {e}")
        return False

def test_generate_work_manual():
    """测试工作手册生成"""
    print("\n测试工作手册生成...")
    url = f"{BASE_URL}/api/generate_work_manual"
    data = {
        "line_design": {
            "name": "齐鲁文化探秘七日行",
            "destination": "山东",
            "origin": "北京",
            "end_location": "北京",
            "price": "3980元/人",
            "booking_info": "提前7天预订",
            "cancellation_policy": "出发前3天可全额退款"
        },
        "staff_name": "张三"
    }
    
    try:
        response = requests.post(url, json=data)
        result = response.json()
        
        if result.get('success'):
            print("✓ 工作手册生成成功")
            print(f"提示词长度: {len(result.get('prompt', ''))} 字符")
            return True
        else:
            print("✗ 工作手册生成失败")
            return False
    except Exception as e:
        print(f"✗ 请求失败: {e}")
        return False

if __name__ == "__main__":
    print("=" * 50)
    print("AI研学旅游课程与线路设计系统 - API测试")
    print("=" * 50)
    
    results = []
    results.append(("课程设计", test_generate_course()))
    results.append(("线路设计", test_generate_line()))
    results.append(("指导手册", test_generate_guide_manual()))
    results.append(("研学手册", test_generate_study_manual()))
    results.append(("产品说明书", test_generate_product_manual()))
    results.append(("工作手册", test_generate_work_manual()))
    
    print("\n" + "=" * 50)
    print("测试结果汇总")
    print("=" * 50)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for name, result in results:
        status = "✓ 通过" if result else "✗ 失败"
        print(f"{name:12} {status}")
    
    print(f"\n总计: {passed}/{total} 通过")
    
    if passed == total:
        print("\n🎉 所有测试通过！")
    else:
        print(f"\n⚠️  有 {total - passed} 个测试失败")
