from workflow import PowerliftingPlanningSystem
from utils.plan_formatter import TrainingPlanFormatter
import os
from dotenv import load_dotenv

load_dotenv()

def example_basic_usage():
    print("示例1：基本使用")
    print("=" * 50)
    
    api_key = os.getenv("OPENAI_API_KEY")
    system = PowerliftingPlanningSystem(api_key=api_key, model="gpt-4")
    system.initialize(use_rag=True)
    
    user_input = "我目前深蹲100kg 5x5，卧推70kg 5x5，硬拉120kg 5x5，体重75kg，训练1年"
    user_goal = "想在三个月内深蹲突破120kg"
    
    result = system.create_training_plan(user_input, user_goal)
    
    formatted_plan = TrainingPlanFormatter.format_plan_for_display(result["final_plan"])
    print(formatted_plan)

def example_with_feedback():
    print("\n示例2：带反馈的动态调整")
    print("=" * 50)
    
    api_key = os.getenv("OPENAI_API_KEY")
    system = PowerliftingPlanningSystem(api_key=api_key, model="gpt-4")
    system.initialize(use_rag=True)
    
    user_input = "我目前深蹲100kg 5x5，卧推70kg 5x5，硬拉120kg 5x5，体重75kg，训练1年"
    user_goal = "想在三个月内深蹲突破120kg"
    
    result = system.create_training_plan(user_input, user_goal)
    
    feedback = "本周训练完成度80%，深蹲感觉比较吃力，RPE 9，卧推和硬拉正常，RPE 7"
    adjustment_result = system.adjust_training_plan(user_input, user_goal, feedback)
    
    formatted_adjustment = TrainingPlanFormatter.format_adjustment(adjustment_result["adjustment_result"])
    print(formatted_adjustment)

def example_knowledge_retrieval():
    print("\n示例3：知识库检索")
    print("=" * 50)
    
    api_key = os.getenv("OPENAI_API_KEY")
    system = PowerliftingPlanningSystem(api_key=api_key, model="gpt-4")
    system.initialize(use_rag=True)
    
    periodization_theory = system.get_periodization_theory("中级")
    print("\n周期化理论（中级）：")
    for i, theory in enumerate(periodization_theory, 1):
        print(f"\n{i}. {theory[:200]}...")
    
    exercise_technique = system.get_exercise_technique("深蹲")
    print("\n\n深蹲技术要点：")
    for i, technique in enumerate(exercise_technique["technique"], 1):
        print(f"\n{i}. {technique[:200]}...")

if __name__ == "__main__":
    example_basic_usage()
    example_with_feedback()
    example_knowledge_retrieval()
