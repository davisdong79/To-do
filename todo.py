import json
import os
from datetime import datetime

DATA_FILE = "todos.json"

def load_todos():
    """加载待办事项"""
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_todos(todos):
    """保存待办事项"""
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(todos, f, ensure_ascii=False, indent=2)

def show_todos(todos):
    """显示所有待办"""
    if not todos:
        print("\n📭 暂无待办事项\n")
        return
    
    print("\n" + "="*40)
    print("📋 待办事项列表")
    print("="*40)
    for i, todo in enumerate(todos, 1):
        status = "✅" if todo["done"] else "⬜"
        created = todo.get("created", "未知")
        print(f"{i}. {status} {todo['title']} (创建于: {created})")
    print("="*40 + "\n")

def add_todo(todos):
    """添加待办"""
    title = input("请输入待办事项: ").strip()
    if not title:
        print("❌ 内容不能为空")
        return
    
    todo = {
        "title": title,
        "done": False,
        "created": datetime.now().strftime("%Y-%m-%d %H:%M")
    }
    todos.append(todo)
    save_todos(todos)
    print(f"✅ 已添加: {title}")

def toggle_todo(todos):
    """标记完成/未完成"""
    show_todos(todos)
    try:
        num = int(input("请输入要切换状态的序号: "))
        if 1 <= num <= len(todos):
            todos[num-1]["done"] = not todos[num-1]["done"]
            status = "已完成" if todos[num-1]["done"] else "未完成"
            save_todos(todos)
            print(f"✅ 已标记为{status}")
        else:
            print("❌ 无效的序号")
    except ValueError:
        print("❌ 请输入数字")

def delete_todo(todos):
    """删除待办"""
    show_todos(todos)
    try:
        num = int(input("请输入要删除的序号: "))
        if 1 <= num <= len(todos):
            deleted = todos.pop(num-1)
            save_todos(todos)
            print(f"🗑️ 已删除: {deleted['title']}")
        else:
            print("❌ 无效的序号")
    except ValueError:
        print("❌ 请输入数字")

def main():
    todos = load_todos()
    
    while True:
        print("\n🐍 Python 待办事项工具")
        print("1. 查看待办")
        print("2. 添加待办")
        print("3. 切换完成状态")
        print("4. 删除待办")
        print("5. 退出")
        
        choice = input("\n请选择操作 (1-5): ").strip()
        
        if choice == "1":
            show_todos(todos)
        elif choice == "2":
            add_todo(todos)
        elif choice == "3":
            toggle_todo(todos)
        elif choice == "4":
            delete_todo(todos)
        elif choice == "5":
            print("👋 再见！")
            break
        else:
            print("❌ 无效的选择")

if __name__ == "__main__":
    main()