import pandas as pd 
import matplotlib.pyplot as plt 

udaiveersingh = pd.read_csv("Hr_attendance_cleaned.csv")



department_hours = udaiveersingh.groupby("department")["hours_worked"].sum()

department_performance = udaiveersingh.groupby("department")["performance_rating"].mean()

attendance_count = udaiveersingh["attendance_status"].value_counts()

workmode_count = udaiveersingh["work_mode"].value_counts()

monthly_hours = udaiveersingh.groupby("Month")["hours_worked"].sum()

monthly_attendance = udaiveersingh.groupby("Month")["record_id"].count()

department_late = udaiveersingh.groupby("department")["Is_late"].sum()

department_absent = udaiveersingh.groupby("department")["Is_absent"].sum()

employee_tasks = udaiveersingh.groupby("employee_id")["tasks_completed"].sum()

employee_performance = udaiveersingh.groupby("employee_id")["performance_rating"].mean()

department_analysis = udaiveersingh.groupby("department")[
    ["tasks_completed", "performance_rating", "hours_worked"]
].mean()

workmode_performance = udaiveersingh.groupby("work_mode")["performance_rating"].mean()

department_attendance = udaiveersingh.groupby("department")["record_id"].count()

monthly_late = udaiveersingh.groupby("Month")["Is_late"].sum()

monthly_absent = udaiveersingh.groupby("Month")["Is_absent"].sum()

department_fullday = udaiveersingh.groupby("department")["Full_day_work"].sum()

department_tasks = udaiveersingh.groupby("department")["tasks_completed"].mean()

workmode_hours = udaiveersingh.groupby("work_mode")["hours_worked"].mean()

department_status = udaiveersingh.groupby(
    ["department", "attendance_status"]
).size()

print("All GroupBy Analysis Completed")




plt.figure(figsize=(11, 6))
plt.bar(
    department_hours.index,
    department_hours.values,
    color="teal",
    edgecolor="black",
    width=0.6
)
plt.title("Department-wise Working Hours",fontsize=16, fontweight="bold")
plt.xlabel("Department")
plt.ylabel("Total Working Hours")
plt.xticks(rotation=30)
plt.grid(axis="y", alpha=0.3, linestyle="--")
plt.tight_layout()
plt.savefig("Department_Working_Hours.png", dpi=300)
plt.show()



plt.figure(figsize=(9, 6))
plt.pie(
    attendance_count.values,
    labels=attendance_count.index,
    autopct="%1.1f%%",
    startangle=90,
    explode=[0.05] * len(attendance_count),
    shadow=True,
    wedgeprops={"edgecolor": "white", "linewidth": 2}
)
plt.title("Employee Attendance Distribution",
          fontsize=16, fontweight="bold")
plt.tight_layout()
plt.savefig("Attendance_Distribution.png", dpi=300)
plt.show()




plt.figure(figsize=(12, 6))
plt.plot(
    monthly_hours.index,
    monthly_hours.values,
    color="blue",
    marker="o",
    markersize=8,
    linewidth=2.5,
    markeredgecolor="black"
)
plt.title("Monthly Working Hours Trend",
          fontsize=16, fontweight="bold")
plt.xlabel("Month")
plt.ylabel("Total Working Hours")

plt.xticks(rotation=45)
plt.grid(alpha=0.3, linestyle="--")
plt.tight_layout()
plt.savefig("Monthly_Working_Hours.png", dpi=300)
plt.show()


plt.figure(figsize=(11, 6))
plt.barh(
    department_performance.index,
    department_performance.values,
    color="darkorange",
    edgecolor="black"
)
plt.title("Department-wise Average Performance",
          fontsize=16, fontweight="bold")
plt.xlabel("Average Performance Rating")
plt.ylabel("Department")
plt.grid(axis="x", alpha=0.3, linestyle="--")
plt.tight_layout()
plt.savefig("Department_Performance.png", dpi=300)
plt.show()



employee_analysis = udaiveersingh.groupby("employee_id")[["hours_worked", "tasks_completed"]].sum()
plt.figure(figsize=(11, 6))

plt.scatter(
    employee_analysis["hours_worked"],
    employee_analysis["tasks_completed"],
    s=110,
    color="purple",
    alpha=0.7,
    edgecolors="black"
)
plt.title("Working Hours vs Tasks Completed",fontsize=16, fontweight="bold")

plt.xlabel("Total Working Hours")
plt.ylabel("Total Tasks Completed")
plt.grid(alpha=0.3, linestyle="--")
plt.tight_layout()
plt.savefig("Working_Hours_vs_Tasks.png", dpi=300)
plt.show()




plt.figure(figsize=(12, 6))
plt.fill_between(
    monthly_absent.index,
    monthly_absent.values,
    color="tomato",
    alpha=0.3,
    label="Total Absences"
)
plt.plot(
    monthly_absent.index,
    monthly_absent.values,
    color="red",
    marker="o",
    linewidth=2.5,
    label="Absence Trend"
)
plt.title("Monthly Employee Absence Analysis",fontsize=16, fontweight="bold")
plt.xlabel("Month")
plt.ylabel("Total Absences")
plt.xticks(rotation=45)
plt.legend()
plt.grid(alpha=0.3, linestyle="--")
plt.tight_layout()
plt.savefig("Monthly_Absences.png", dpi=300)
plt.show()



plt.figure(figsize=(10, 6))
plt.bar(
    workmode_count.index,
    workmode_count.values,
    color="cornflowerblue",
    edgecolor="black",
    width=0.6
)
plt.title("Employee Work Mode Distribution",fontsize=16, fontweight="bold")

plt.xlabel("Work Mode")
plt.ylabel("Number of Records")
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.savefig("Work_Mode_Analysis.png", dpi=300)
plt.show()




plt.figure(figsize=(10, 6))
plt.boxplot(
    udaiveersingh["performance_rating"].dropna(),
    patch_artist=True,
    showmeans=True,
    meanline=True
)
plt.title("Employee Performance Rating Distribution",fontsize=16, fontweight="bold")

plt.ylabel("Performance Rating")
plt.grid(axis="y", alpha=0.3, linestyle="--")
plt.tight_layout()
plt.savefig("Performance_Boxplot.png", dpi=300)
plt.show()










# ==========================================
# EMPLOYEE ATTENDANCE & PERFORMANCE DASHBOARD
# ==========================================

fig, ax = plt.subplots(2, 4, figsize=(22, 11))

# 1. Department Working Hours
ax[0, 0].bar(
    department_hours.index,
    department_hours.values,
    color="teal",
    edgecolor="black"
)
ax[0, 0].set_title("Department Working Hours")
ax[0, 0].set_xlabel("Department")
ax[0, 0].set_ylabel("Total Hours")
ax[0, 0].tick_params(axis="x", rotation=45)
ax[0, 0].grid(axis="y", alpha=0.3)


# 2. Attendance Distribution
ax[0, 1].pie(
    attendance_count.values,
    labels=attendance_count.index,
    autopct="%1.1f%%",
    startangle=90
)
ax[0, 1].set_title("Attendance Distribution")


# 3. Monthly Working Hours
ax[0, 2].plot(
    monthly_hours.index,
    monthly_hours.values,
    color="green",
    marker="o",
    linewidth=2
)
ax[0, 2].set_title("Monthly Working Hours")
ax[0, 2].set_xlabel("Month")
ax[0, 2].set_ylabel("Total Hours")
ax[0, 2].tick_params(axis="x", rotation=45)
ax[0, 2].grid(alpha=0.3)


# 4. Department Performance
ax[0, 3].barh(
    department_performance.index,
    department_performance.values,
    color="darkorange"
)
ax[0, 3].set_title("Department Performance")
ax[0, 3].set_xlabel("Average Rating")
ax[0, 3].grid(axis="x", alpha=0.3)


# 5. Working Hours vs Tasks
ax[1, 0].scatter(
    employee_analysis["hours_worked"],
    employee_analysis["tasks_completed"],
    color="purple",
    s=70,
    alpha=0.7,
    edgecolors="black"
)
ax[1, 0].set_title("Hours vs Tasks")
ax[1, 0].set_xlabel("Working Hours")
ax[1, 0].set_ylabel("Tasks Completed")
ax[1, 0].grid(alpha=0.3)


# 6. Monthly Absences
ax[1, 1].fill_between(
    monthly_absent.index,
    monthly_absent.values,
    color="tomato",
    alpha=0.3
)
ax[1, 1].plot(
    monthly_absent.index,
    monthly_absent.values,
    color="red",
    marker="o",
    linewidth=2
)
ax[1, 1].set_title("Monthly Absences")
ax[1, 1].set_xlabel("Month")
ax[1, 1].set_ylabel("Total Absences")
ax[1, 1].tick_params(axis="x", rotation=45)
ax[1, 1].grid(alpha=0.3)


# 7. Work Mode Distribution
ax[1, 2].bar(
    workmode_count.index,
    workmode_count.values,
    color="cornflowerblue",
    edgecolor="black"
)
ax[1, 2].set_title("Work Mode Distribution")
ax[1, 2].set_xlabel("Work Mode")
ax[1, 2].set_ylabel("Records")
ax[1, 2].tick_params(axis="x", rotation=30)
ax[1, 2].grid(axis="y", alpha=0.3)


# 8. Performance Distribution
ax[1, 3].boxplot(
    udaiveersingh["performance_rating"].dropna(),
    patch_artist=True,
    showmeans=True
)
ax[1, 3].set_title("Performance Distribution")
ax[1, 3].set_ylabel("Performance Rating")
ax[1, 3].grid(axis="y", alpha=0.3)

fig.suptitle(
    "Employee Attendance & Performance Analysis",
    fontsize=20,
    fontweight="bold"
)
plt.tight_layout(rect=[0, 0, 1, 0.94])

plt.savefig(
    "Employee_Attendance_Dashboard.png",
    dpi=300,
    bbox_inches="tight"
)
plt.show()













