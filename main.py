import matplotlib.pyplot as plt
import numpy as np

class StudentActivity:
    def __init__(self, name, grades, attendance, extracurricular):
        self.name = name
        self.grades = grades
        self.attendance = attendance
        self.extracurricular = extracurricular
        self.months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 
                      'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'][:len(grades)]
    
    def plot_combined_chart(self, avg_group_attendance=None):
        fig, ax1 = plt.subplots(figsize=(12, 7))
        
        ax1.plot(self.months, self.grades, 'b-', linewidth=2, marker='o', 
                markersize=8, label='Average Grade')
        ax1.set_xlabel('Months')
        ax1.set_ylabel('Grade', color='b')
        ax1.tick_params(axis='y', labelcolor='b')
        ax1.set_ylim(0, 12)
        ax1.grid(True, alpha=0.3)
        ax1.set_title(f'Student Activity: {self.name}', fontweight='bold')
        
        ax2 = ax1.twinx()
        bars = ax2.bar(self.months, self.attendance, alpha=0.6, color='green', 
                      label='Attendance (%)')
        ax2.set_ylabel('Attendance (%)', color='green')
        ax2.tick_params(axis='y', labelcolor='green')
        ax2.set_ylim(0, 100)
        
        if avg_group_attendance:
            ax2.plot(self.months, avg_group_attendance, 'r--', linewidth=2, 
                    marker='x', markersize=8, label='Group Average')
        
        if self.extracurricular:
            activities = list(self.extracurricular.values())[:len(self.months)]
            activity_names = list(self.extracurricular.keys())[:len(self.months)]
            
            colors = plt.cm.tab20(np.linspace(0, 1, len(activities)))
            scatter = ax2.scatter(self.months[:len(activities)], activities, 
                                 c=colors, s=200, marker='D', edgecolors='black',
                                 zorder=5, label='Extracurricular Activities')
            
            for i, (name, value) in enumerate(zip(activity_names, activities)):
                ax2.annotate(name, (i, value), xytext=(0, 15), 
                           textcoords="offset points", ha='center', fontsize=8)
        
        lines1, labels1 = ax1.get_legend_handles_labels()
        lines2, labels2 = ax2.get_legend_handles_labels()
        ax1.legend(lines1 + lines2, labels1 + labels2, loc='upper left')
        
        plt.tight_layout()
        plt.show()
    
    def calculate_bonus_points(self, group_avg_attendance=None):
        bonus = 0
        
        bonus += len(self.extracurricular)
        
        if group_avg_attendance:
            attendance_bonus = max(0, sum(self.attendance) - sum(group_avg_attendance))
            bonus += attendance_bonus * 0.5
        
        return bonus

student = StudentActivity(
    name="John Smith",
    grades=[85, 88, 92, 90, 87, 95, 93, 91, 89, 94, 96, 92],
    attendance=[95, 92, 88, 90, 93, 96, 85, 91, 94, 90, 93, 95],
    extracurricular={
        "Science Club": 12,
        "Sports Team": 18,
        "Music Band": 8,
        "Volunteering": 6,
        "Coding Club": 10
    }
)
    
group_avg = [90, 89, 85, 88, 90, 92, 82, 87, 90, 88, 89, 91]
    
student.plot_combined_chart(avg_group_attendance=group_avg)
    
bonus_points = student.calculate_bonus_points(group_avg_attendance=group_avg)
print(f"Bonus points for {student.name}: {bonus_points}")