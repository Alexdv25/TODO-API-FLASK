def create_task(task_data):
    # פונקציה שמקבלת נתונים גולמיים ומחזירה מבנה נתונים מסודר למשימה חדשה
    return {
        "title": task_data['title'], # כותרת המשימה
        "is_completed": False        # משימה חדשה תמיד נוצרת כלא הושלמה
    }
