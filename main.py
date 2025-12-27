#import all related libraries and json file for data storage
import json
import os
import sys   #for exiting program
from datetime import datetime

# ====================== COLOR AND DESIGN FUNCTIONS ======================
class Colors:
    """Color codes for terminal output"""
    RESET = "\033[0m"
    BOLD = "\033[1m"
    RED = "\033[91m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    BLUE = "\033[94m"
    PURPLE = "\033[95m"
    CYAN = "\033[96m"
    WHITE = "\033[97m"

def clear_screen():
    """Clear the terminal screen"""
    os.system('cls' if os.name == 'nt' else 'clear')

def print_header():
    """Print a beautiful header"""
    clear_screen()
    print(f"{Colors.CYAN}{'='*60}{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.BLUE}{' '*15}📝 TASK MANAGEMENT SYSTEM 📝{Colors.RESET}")
    print(f"{Colors.CYAN}{'='*60}{Colors.RESET}\n")

def print_menu():
    """Print the main menu with better design"""
    print(f"{Colors.BOLD}{Colors.PURPLE}MAIN MENU{Colors.RESET}")
    print(f"{Colors.WHITE}{'─'*50}{Colors.RESET}")
    print(f"{Colors.GREEN}1.{Colors.RESET} ➕ {Colors.BOLD}Add New Task{Colors.RESET}")
    print(f"{Colors.GREEN}2.{Colors.RESET} 👁  {Colors.BOLD}View All Tasks{Colors.RESET}")
    print(f"{Colors.GREEN}3.{Colors.RESET} ✅  {Colors.BOLD}Mark Task as Completed{Colors.RESET}")
    print(f"{Colors.GREEN}4.{Colors.RESET} 🗑  {Colors.BOLD}Delete Task{Colors.RESET}")
    print(f"{Colors.GREEN}5.{Colors.RESET} 📊 {Colors.BOLD}View Statistics{Colors.RESET}")
    print(f"{Colors.RED}6.{Colors.RESET} 🚪 {Colors.BOLD}Exit{Colors.RESET}")
    print(f"{Colors.WHITE}{'─'*50}{Colors.RESET}")

def print_success(message):
    """Print success message"""
    print(f"\n{Colors.GREEN}✅ {message}{Colors.RESET}")

def print_error(message):
    """Print error message"""
    print(f"\n{Colors.RED}❌ {message}{Colors.RESET}")

def print_warning(message):
    """Print warning message"""
    print(f"\n{Colors.YELLOW}⚠️  {message}{Colors.RESET}")

# ====================== ENHANCED TASKSTORE CLASS ======================
class TaskStore:
    def __init__(self):
        self.tasks = [] #all task array here will store
        self.data_file = "data/tasks.json"
        self.load_tasks() #Load tasks when program starts
    #show the all task
    def load_tasks(self):
        """Load tasks from JSON file"""
        try:
            # Create data directory if it doesn't exist
            os.makedirs("data", exist_ok=True)
            
            if os.path.exists(self.data_file):
                with open(self.data_file, "r") as f:
                    self.tasks = json.load(f)
            else:
                self.tasks = [] # empty task list
        except (json.JSONDecodeError, FileNotFoundError):
            self.tasks = []
    #<=====Save tasks to JSON file===>
    def save_tasks(self):
        """Save tasks to JSON file"""
        with open(self.data_file, "w") as f:
            json.dump(self.tasks, f, indent=2)
    
    def add_task(self, title, description=""):
        """Add a new task"""
        if not title.strip():
            return None
        
        task_id = len(self.tasks) + 1 if self.tasks else 1
        
        task = {
            "id": task_id,
            "title": title.strip(),
            "description": description.strip(),
            "completed": False,
            "created_at": datetime.now().strftime("%Y-%m-%d %H:%M")
        }
        
        self.tasks.append(task)
        self.save_tasks()
        return task
    
    def get_all_tasks(self):
        """Return all tasks"""
        return self.tasks
    #<==Get task by ID====>
    def get_task_by_id(self, task_id):
        """Get task by ID"""
        for task in self.tasks:
            if task["id"] == task_id:
                return task
        return None
    #<=== Mark task as completed ==>
    def mark_completed(self, task_id):
        """Mark task as completed"""
        task = self.get_task_by_id(task_id)
        if task:
            task["completed"] = True
            self.save_tasks()
            return True
        return False
    #<===Delete a task===>
    def delete_task(self, task_id):
        """Delete a task"""
        task = self.get_task_by_id(task_id)
        if task:
            self.tasks.remove(task)
            self.save_tasks()
            return True
        return False
    
    def get_statistics(self):
        """Get task statistics"""
        total = len(self.tasks)
        completed = sum(1 for task in self.tasks if task["completed"])
        pending = total - completed
        
        completion_rate = (completed / total * 100) if total > 0 else 0
        
        return {
            "total": total,
            "completed": completed,
            "pending": pending,
            "completion_rate": completion_rate
        }

# ====================== ENHANCED DISPLAY FUNCTIONS ======================
def display_tasks_table(tasks):
    """Display tasks in a formatted table"""
    if not tasks:
        print(f"{Colors.YELLOW}No tasks found. Start by adding some tasks! 📝{Colors.RESET}")
        return
    
    print(f"\n{Colors.BOLD}{Colors.CYAN}{'📋 TASK LIST':^60}{Colors.RESET}")
    print(f"{Colors.WHITE}{'━'*60}{Colors.RESET}")
    print(f"{Colors.BOLD}{'ID':<5} {'Title':<25} {'Status':<15} {'Created':<15}{Colors.RESET}")
    print(f"{Colors.WHITE}{'━'*60}{Colors.RESET}")
    
    for task in tasks:
        # Format status with colors
        if task["completed"]:
            status = f"{Colors.GREEN}✅ Completed{Colors.RESET}"
        else:
            status = f"{Colors.YELLOW}⏳ Pending{Colors.RESET}"
        
        # Truncate long titles
        title = task["title"][:22] + "..." if len(task["title"]) > 22 else task["title"]
        
        # Format creation date
        created = task.get("created_at", "N/A")[:10]
        
        print(f"{Colors.BLUE}{task['id']:<5}{Colors.RESET} {title:<25} {status:<15} {created:<15}")
    
    print(f"{Colors.WHITE}{'━'*60}{Colors.RESET}")
    print(f"{Colors.BOLD}Total Tasks: {len(tasks)}{Colors.RESET}\n")

def display_statistics(store):
    """Display task statistics"""
    stats = store.get_statistics()
    
    print(f"\n{Colors.BOLD}{Colors.PURPLE}{'📊 TASK STATISTICS':^60}{Colors.RESET}")
    print(f"{Colors.WHITE}{'━'*60}{Colors.RESET}")
    
    if stats["total"] == 0:
        print(f"{Colors.YELLOW}No tasks available. Add some tasks to see statistics!{Colors.RESET}")
    else:
        # Display basic stats
        print(f"{Colors.CYAN}{'Total Tasks:':<20}{Colors.RESET} {Colors.BOLD}{stats['total']}{Colors.RESET}")
        print(f"{Colors.GREEN}{'Completed:':<20}{Colors.RESET} {Colors.BOLD}{stats['completed']}{Colors.RESET}")
        print(f"{Colors.YELLOW}{'Pending:':<20}{Colors.RESET} {Colors.BOLD}{stats['pending']}{Colors.RESET}")
        print(f"{Colors.BLUE}{'Completion Rate:':<20}{Colors.RESET} {Colors.BOLD}{stats['completion_rate']:.1f}%{Colors.RESET}")
        
        # Progress bar
        print(f"\n{Colors.BOLD}Progress:{Colors.RESET}")
        bar_length = 40
        filled = int(stats["completion_rate"] * bar_length / 100)
        progress_bar = f"{Colors.GREEN}{'█' * filled}{Colors.RESET}{Colors.WHITE}{'░' * (bar_length - filled)}{Colors.RESET}"
        print(f"[{progress_bar}] {stats['completion_rate']:.1f}%")
        
        # Additional insights
        if stats["completed"] == stats["total"]:
            print(f"\n{Colors.GREEN}🎉 All tasks completed! Excellent work!{Colors.RESET}")
        elif stats["completed"] == 0:
            print(f"\n{Colors.YELLOW}📝 No tasks completed yet. Let's get started!{Colors.RESET}")
        elif stats["completion_rate"] >= 75:
            print(f"\n{Colors.GREEN}🌟 Great progress! You're almost done!{Colors.RESET}")
        elif stats["completion_rate"] >= 50:
            print(f"\n{Colors.CYAN}👍 Good work! Keep going!{Colors.RESET}")
        else:
            print(f"\n{Colors.YELLOW}💪 You've made a start! Keep at it!{Colors.RESET}")
    
    print(f"{Colors.WHITE}{'━'*60}{Colors.RESET}")

def display_quick_stats(store):
    """Display quick statistics on main screen"""
    stats = store.get_statistics()
    if stats["total"] > 0:
        print(f"{Colors.YELLOW}📋 You have {stats['pending']} pending task(s) out of {stats['total']} total{Colors.RESET}")
        if stats["pending"] > 0:
            print(f"{Colors.CYAN}   Completion rate: {stats['completion_rate']:.1f}%{Colors.RESET}")
        print()

# ====================== MAIN APPLICATION ======================
def main():
    store = TaskStore()
    
    while True:
        print_header()
        
        # Show quick stats if there are tasks
        display_quick_stats(store)
        
        # Display menu
        print_menu()
        
        # Get user choice
        choice = input(f"\n{Colors.BOLD}Enter your choice (1-6): {Colors.RESET}").strip()
        
        if choice == "1":  # Add New Task
            print_header()
            print(f"{Colors.BOLD}{Colors.CYAN}➕ ADD NEW TASK{Colors.RESET}")
            print(f"{Colors.WHITE}{'─'*50}{Colors.RESET}")
            
            title = input(f"\n{Colors.GREEN}Task Title: {Colors.RESET}").strip()
            
            if not title:
                print_error("Task title cannot be empty!")
                input(f"\n{Colors.YELLOW}Press Enter to continue...{Colors.RESET}")
                continue
            
            description = input(f"{Colors.GREEN}Description (optional): {Colors.RESET}").strip()
            
            task = store.add_task(title, description)
            if task:
                print_success(f"Task '{title}' added successfully! (ID: {task['id']})")
            else:
                print_error("Failed to add task!")
            
            input(f"\n{Colors.YELLOW}Press Enter to continue...{Colors.RESET}")
        
        elif choice == "2":  # View All Tasks
            print_header()
            print(f"{Colors.BOLD}{Colors.CYAN}👁  VIEW ALL TASKS{Colors.RESET}")
            print(f"{Colors.WHITE}{'─'*50}{Colors.RESET}")
            
            tasks = store.get_all_tasks()
            display_tasks_table(tasks)
            
            input(f"\n{Colors.YELLOW}Press Enter to continue...{Colors.RESET}")
        
        elif choice == "3":  # Mark Task as Completed
            print_header()
            print(f"{Colors.BOLD}{Colors.CYAN}✅ MARK TASK AS COMPLETED{Colors.RESET}")
            print(f"{Colors.WHITE}{'─'*50}{Colors.RESET}")
            
            tasks = store.get_all_tasks()
            if not tasks:
                print_warning("No tasks available to mark as complete.")
            else:
                display_tasks_table(tasks)
                
                try:
                    task_id = int(input(f"\n{Colors.GREEN}Enter Task ID to mark as completed: {Colors.RESET}").strip())
                    
                    if store.mark_completed(task_id):
                        print_success(f"Task {task_id} marked as completed! ✅")
                    else:
                        print_error(f"Task with ID {task_id} not found!")
                
                except ValueError:
                    print_error("Please enter a valid number!")
            
            input(f"\n{Colors.YELLOW}Press Enter to continue...{Colors.RESET}")
        
        elif choice == "4":  # Delete Task
            print_header()
            print(f"{Colors.BOLD}{Colors.CYAN}🗑  DELETE TASK{Colors.RESET}")
            print(f"{Colors.WHITE}{'─'*50}{Colors.RESET}")
            
            tasks = store.get_all_tasks()
            if not tasks:
                print_warning("No tasks available to delete.")
            else:
                display_tasks_table(tasks)
                
                try:
                    task_id = int(input(f"\n{Colors.GREEN}Enter Task ID to delete: {Colors.RESET}").strip())
                    
                    # Ask for confirmation
                    confirm = input(f"{Colors.RED}Are you sure you want to delete this task? (y/N): {Colors.RESET}").strip().lower()
                    
                    if confirm == 'y' or confirm == 'yes':
                        if store.delete_task(task_id):
                            print_success(f"Task {task_id} deleted successfully! 🗑️")
                        else:
                            print_error(f"Task with ID {task_id} not found!")
                    else:
                        print_warning("Deletion cancelled.")
                
                except ValueError:
                    print_error("Please enter a valid number!")
            
            input(f"\n{Colors.YELLOW}Press Enter to continue...{Colors.RESET}")
        
        elif choice == "5":  # View Statistics
            print_header()
            display_statistics(store)
            input(f"\n{Colors.YELLOW}Press Enter to continue...{Colors.RESET}")
        
        elif choice == "6":  # Exit
            print_header()
            print(f"{Colors.BOLD}{Colors.BLUE}Thank you for using Task Management System!{Colors.RESET}")
            print(f"{Colors.GREEN}Goodbye! 👋{Colors.RESET}\n")
            sys.exit(0)
        
        else:
            print_error("Invalid choice! Please enter a number between 1-6.")
            input(f"\n{Colors.YELLOW}Press Enter to continue...{Colors.RESET}")

# ====================== START APPLICATION ======================
if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n\n{Colors.YELLOW}Program interrupted. Goodbye! 👋{Colors.RESET}")
    except Exception as e:
        print(f"\n{Colors.RED}An unexpected error occurred: {e}{Colors.RESET}")
        print(f"{Colors.YELLOW}Please check your data files and try again.{Colors.RESET}")
        