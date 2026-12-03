import numpy as np
import pandas as pd

n = 10000

data = {
    "Student_ID": range(1, n + 1),
    "Age": np.random.randint(18, 26, n),
    "Marks": np.random.randint(30, 100, n),
    "Attendance": np.random.randint(50, 101, n)
}

df = pd.DataFrame(data)

df.to_excel("students_data.xlsx", index=False)

print("Data successfully students_data.xlsx mein save ho gaya hai!")
