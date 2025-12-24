# -*- coding: utf-8 -*-
"""
Created on Tue Dec 23 00:10:30 2025

@author: Admin
"""

import pandas as pd
df=pd.read_excel(r"C:\Users\Admin\Downloads\Evaluation form (1-207).xlsx")
# تنظيف أسماء الأعمدة
df.columns = df.columns.str.strip()

# تحويل Completion time إلى تاريخ فعلي
df["Completion time"] = pd.to_datetime(df["Completion time"])

print("عدد الصفوف قبل الترتيب والحذف:", len(df))

# ✅ ترتيب حسب وقت الإنهاء (الأقدم → الأحدث)
df_sorted = df.sort_values(by="Completion time")

# ✅ حفظ نسخة قبل الحذف للمقارنة
df_before = df_sorted.copy()

# ✅ حذف المكررين مع الإبقاء على الأحدث فقط
df_sorted.drop_duplicates(subset="Full name", keep="last", inplace=True)

print("عدد الصفوف بعد الحذف:", len(df_sorted))

# ✅ استخراج الأسماء التي تم حذفها
deleted = df_before[~df_before.index.isin(df_sorted.index)]

print("\n✅ الأسماء التي تم حذفها:")
if deleted.empty:
    print("لا يوجد أي اسم تم حذفه")
else:
    print(deleted["Full name"].value_counts())

# ✅ تحديث الجدول الأصلي مباشرة
df = df_sorted.copy()

print("\n✅ تم ترتيب البيانات وحذف القديم والإبقاء على الأحدث بنجاح")




df.columns = df.columns.str.strip()
df.columns = df.columns.str.replace(' ', '', regex=False)
df.columns = df.columns.str.replace(':', '', regex=False)
df.columns = df.columns.str.replace('?', '', regex=False)

df.rename(columns={
    'Majer': 'sdkmajer', #student_majer
    'Majer ': 'student_majer',#
    'Age': 'Age',
    'Gender': 'Gender',
    'The field he/she desires': 'Desired_Field',
    'coding  (20 Marks)': 'Coding_Marks',
    'Start time': 'Start_Time',
    'Completion time': 'Completion_Time',
    'Full name': 'Full_Name',
    'number of courses (in the track)': 'Track_Courses_Count',
    'number of course( for student)': 'Student_Course_Number'
}, inplace=True)

# First, let's get the exact full column name to avoid truncation issues.
long_column_name = df.columns[23]
print(f"The exact full column name is:\n{long_column_name}")

# Now, rename the column using its exact name.
df.rename(columns={long_column_name: 'Start Point Course Info'}, inplace=True)

df.drop(columns=["ID","Email","Name","Last modified time","Full_Name","Track_Courses_Count","Student_Course_Number"], inplace=True)
problematic_column_name = df.columns[-1]
df.drop(columns=[problematic_column_name], inplace=True)

df.rename(columns={"Section 1 Logical Reasoning (16.5 Marks)":'logical_reasoning','Section 2 Memory and Recall (5 Marks)':'memory_recall','Section 3 Problem-Solving (15 Marks)':'problem_solving','Section 4 Analytical Thinking (15 Marks)':'analytical_thinking','Section 5 Abstract Thinking (5 Marks)':'abstract_thinking','Section 6 Critical Evaluation (10 Marks)':'critical_evaluation','Section 7 Mathematical Reasoning (10 Marks)':'math_reasoning','Section 8 Decision Making (3.5 Marks)':'decision_making','Section 9 Comprehension (10 Marks)':'comprehension','Section 10 Spatial Intelligence (5 Marks)':'spatial_intelligence'},inplace=True)

df['Start_Time'] = pd.to_datetime(df['Start_Time'], errors='coerce')
df['Completion_Time'] = pd.to_datetime(df['Completion_Time'], errors='coerce')
df['Long_time'] = df['Completion_Time'] - df['Start_Time']
df['Long_time'] = df['Long_time'].dt.total_seconds() / 60
df.drop(columns=["Start_Time","Completion_Time"], inplace=True)
# توحيد النص
df["Desired_Field"] = df["Desired_Field"].str.lower().str.strip()

# توحيد القيم
df["Desired_Field"] = df["Desired_Field"].replace({
    # Programming (مع Python)
    "python": "programming",
    "intro+python": "programming",
    "intro+paython": "programming",
    "intro+logic+python": "programming",
    "lntro+python": "programming",
    "c++": "programming",
    "it": "programming",
    "برمجة": "programming",

    # NetPy (بس اللي فيه CCNA)
    "intro+python+ccna": "netpy",

    # Design
    "تصميم": "design",
    "جرافيك ديزاين": "design",

    # Intro
    "intro": "intro",
    "without intro": "intro"
})

df["Desired_Field"] = df["Desired_Field"].replace({
    "intro+logic+python": "programming",
    "intro+ai+logic": "ai"
})
df["Desired_Field"] = (
    df["Desired_Field"]
    .str.lower()
    .str.replace(" ", "")
)

df["Desired_Field"] = df["Desired_Field"].replace({
    "intro+logic+python": "programming"
})
df["Desired_Field"] = df["Desired_Field"].replace({
    "intro": "network"
})
print(df["Desired_Field"].value_counts())
from sklearn.preprocessing import LabelEncoder

# إنشاء المشفّر
le = LabelEncoder()

# تطبيق الليبل إنكودينغ
df["Desired_Field_Encoded"] = le.fit_transform(df["Desired_Field"])

# عرض النتيجة
print(df)

df.drop(columns=["Desired_Field"], inplace=True)

from sklearn.preprocessing import LabelEncoder

# Diagnostic: Print all column names to see their exact string representation
print("Current columns:", df.columns.tolist())

# Find the exact gender column name (e.g., if there's a hidden char or typo)
gender_col = None
for col in df.columns:
    if "gender" in col.lower(): # Case-insensitive check for 'gender'
        gender_col = col
        break

if gender_col is None:
    # If no column containing 'gender' is found, raise a more informative error
    raise KeyError("No column containing 'gender' found in the dataframe after checking all columns.")

# إنشاء المشفّر
le_gender = LabelEncoder()

# تطبيق الليبل إنكودينغ باستخدام الاسم الصحيح للعمود
df["Gender_Encoded"] = le_gender.fit_transform(df[gender_col])
df.drop(columns=[gender_col], inplace=True)
from sklearn.preprocessing import LabelEncoder

# إنشاء المشفّر
le_major = LabelEncoder()

# تطبيق الليبل إنكودينغ
df["student_majer_encoded"] = le_major.fit_transform(df["student_majer"])

# عرض النتيجة
print(df[["student_majer", "student_majer_encoded"]])
df.drop(columns=["student_majer"], inplace=True)

from sklearn.preprocessing import LabelEncoder

# إنشاء المشفّر
le_sdkmajer = LabelEncoder()

# تطبيق Label Encoding
df["sdkmajer_encoded"] = le_sdkmajer.fit_transform(df["sdkmajer"])

# حذف العمود الأصلي
df = df.drop(columns=["sdkmajer"])

# عرض النتيجة
print(df.head())

# خريطة الترميز لمعرفة كل قيمة أخذت أي رقم
sdkmajer_map = dict(zip(le_sdkmajer.classes_, le_sdkmajer.transform(le_sdkmajer.classes_)))
print(sdkmajer_map)

# تعبئة Missing values بالقيمة -1
df['coding (20 Marks)'] = df['coding (20 Marks)'].fillna(-1)

# التأكد
print(df['coding (20 Marks)'].isnull().sum())  # النتيجة:
from sklearn.model_selection import train_test_split

# افترضنا أن العمود الهدف هو "target" (غيره حسب عمودك)
X = df.drop(columns=["sdkmajer_encoded"])  # الميزات
y = df["sdkmajer_encoded"]                 # الهدف

# تقسيم الداتا: 80% تدريب و20% اختبار
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# عرض الأحجام
print("حجم بيانات التدريب:", X_train.shape)
print("حجم بيانات الاختبار:", X_test.shape)
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
import numpy as np

# Identify columns that are still objects and should be numeric
object_cols = X_train.select_dtypes(include='object').columns

for col in object_cols:
    if col == 'coding (20 Marks)':
        # For 'coding (20 Marks)', replace non-numeric with -1 after coercing
        X_train[col] = pd.to_numeric(X_train[col], errors='coerce').fillna(-1)
        X_test[col] = pd.to_numeric(X_test[col], errors='coerce').fillna(-1)
    else:
        # Convert to numeric, coerce errors to NaN, then fill NaNs with the mean for other object columns
        X_train[col] = pd.to_numeric(X_train[col], errors='coerce')
        X_test[col] = pd.to_numeric(X_test[col], errors='coerce')

        # Fill NaNs with the mean of the training data column
        mean_val = X_train[col].mean()
        X_train[col].fillna(mean_val, inplace=True)
        X_test[col].fillna(mean_val, inplace=True)

# إنشاء موديل Random Forest بأفضل معاملات شائعة
rf = RandomForestClassifier(
    n_estimators=200,
    max_depth=10,
    min_samples_split=5,
    min_samples_leaf=2,
    max_features='sqrt',
    random_state=42
)

# تدريب الموديل
rf.fit(X_train, y_train)

# التنبؤ على Test set
y_pred = rf.predict(X_test)

# تقييم الأداء
print("Accuracy:", accuracy_score(y_test, y_pred))
print(classification_report(y_test, y_pred))
import joblib
joblib.dump(rf, "model.pkl")                  # Random Forest model
joblib.dump(le_sdkmajer, "le_sdkmajer.pkl")  # Student major encoder
joblib.dump(le_major, "le_major.pkl")        # Desired Field encoder
joblib.dump(le_gender, "le_gender.pkl")      # Gender encoder
joblib.dump(le, "le_desired_field.pkl")      # Desired Field LabelEncoder الجديد

print("✅ Model and Encoders saved successfully!")



