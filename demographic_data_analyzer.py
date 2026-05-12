import pandas as pd

datos = {
    'age': [39, 50, 38, 53, 28],
    'race': ['White', 'White', 'White', 'Black', 'Black'],
    'sex': ['Male', 'Male', 'Male', 'Male', 'Female'],
    'education': ['Bachelors', 'Bachelors', 'HS-grad', '11th', 'Bachelors'],
    'salary': ['<=50K', '<=50K', '<=50K', '<=50K', '<=50K'],
    'native-country': ['United-States', 'United-States', 'United-States', 'United-States', 'Cuba'],
    'occupation': ['Adm-clerical', 'Exec-managerial', 'Handlers-cleaners', 'Handlers-cleaners', 'Prof-specialty'],
    'hours-per-week': [40, 13, 40, 40, 40]
}

df = pd.DataFrame(datos)


#1

race_count = df["race"].value_counts()
print (race_count)
#2

media_of_man = round(df[df['sex'] == 'Male']['age'].mean(), 1)
print (media_of_man) 

#3
bachilor_porcentaje = round((df['education'] == 'Bachelors').mean() *100, 1)

print(bachilor_porcentaje)

#4
advanced_edu = df['education'].isin(['Bachelors', 'Masters', 'Doctorate'])
advanced_rich = df[advanced_edu & (df['salary'] == '>50K')]
advanced_percent = round((len(advanced_rich) / len(df[advanced_edu])) * 100, 1)
print(advanced_percent)

#5
non_advanced = ~df['education'].isin(['Bachelors', 'Masters', 'Doctorate'])
non_advanced_rich = df[non_advanced & (df['salary'] == '>50K')]
non_advanced_percent = round((len(non_advanced_rich) / len(df[non_advanced])) * 100, 1)
print(non_advanced_percent)

#6
min_work_hours = df['hours-per-week'].min()
print(min_work_hours)

#7
min_hours = df['hours-per-week'].min()
min_hours_workers = df[df['hours-per-week'] == min_hours]
rich_percent_min_hours = round((min_hours_workers['salary'] == '>50K').mean() * 100, 1)
print(rich_percent_min_hours)

#9

country_rich = df[df['salary'] == '>50K']['native-country'].value_counts()


country_total = df['native-country'].value_counts()


country_percent = (country_rich / country_total * 100).round(1)


highest_percentage_country = country_percent.idxmax()
highest_percentage = country_percent.max()

print(highest_percentage_country)
print(highest_percentage)

#9
india_rich = df[(df['native-country'] == 'India') & (df['salary'] == '>50K')]
india_occupation = india_rich['occupation'].value_counts().idxmax()
print(india_occupation)