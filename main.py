import os
from dotenv import load_dotenv
from workflow import PowerliftingPlanningSystem
from utils.plan_formatter import TrainingPlanFormatter

load_dotenv()

def main():
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise ValueError("Please set OPENAI_API_KEY in .env file")
    
    system = PowerliftingPlanningSystem(api_key=api_key, model="gpt-4")
    
    print("正在初始化力量举规划系统...")
    system.initialize(use_rag=True)
    print("系统初始化完成！")
    
    user_input = input("\n请输入您的训练情况：\n")
    user_goal = input("\n请输入您的训练目标：\n")
    
    print("\n正在生成训练计划...")
    result = system.create_training_plan(user_input, user_goal)
    
    print("\n" + "=" * 60)
    print("训练计划生成完成！")
    print("=" * 60)
    
    formatted_plan = TrainingPlanFormatter.format_plan_for_display(result["final_plan"])
    print(formatted_plan)
    
    save_option = input("\n是否保存训练计划？(y/n): ")
    if save_option.lower() == 'y':
        filename = input("请输入文件名（不含扩展名）: ")
        TrainingPlanFormatter.export_to_markdown(result["final_plan"], f"{filename}.md")
        TrainingPlanFormatter.export_to_json(result["final_plan"], f"{filename}.json")
        print(f"训练计划已保存为 {filename}.md 和 {filename}.json")
    
    feedback_option = input("\n是否需要根据训练反馈调整计划？(y/n): ")
    if feedback_option.lower() == 'y':
        feedback = input("请输入您的训练反馈：\n")
        
        print("\n正在调整训练计划...")
        adjustment_result = system.adjust_training_plan(user_input, user_goal, feedback)
        
        formatted_adjustment = TrainingPlanFormatter.format_adjustment(adjustment_result["adjustment_result"])
        print(formatted_adjustment)
        
        save_adjustment = input("\n是否保存调整后的计划？(y/n): ")
        if save_adjustment.lower() == 'y':
            filename = input("请输入文件名（不含扩展名）: ")
            TrainingPlanFormatter.export_to_markdown(
                adjustment_result["adjustment_result"], 
                f"{filename}_adjusted.md"
            )
            print(f"调整后的计划已保存为 {filename}_adjusted.md")

if __name__ == "__main__":
    main()
