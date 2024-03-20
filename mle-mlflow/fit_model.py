from catboost import CatBoostClassifier
from sklearn.pipeline import Pipeline
from catboost import CatBoostClassifier
from category_encoders import CatBoostEncoder
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler

# Создание модели CatBoostClassifier
model = CatBoostClassifier(auto_class_weights='Balanced', verbose=250)

# Выделение категориальных признаков
cat_features = X_test.select_dtypes(include='object')
potential_binary_features = cat_features.nunique() == 2
binary_cat_features = cat_features[potential_binary_features[potential_binary_features].index]
other_cat_features = cat_features[potential_binary_features[~potential_binary_features].index]

# Выделение числовых признаков
num_features = X_test.select_dtypes(['float'])

# Создание препроцессора
preprocessor = ColumnTransformer(
    [
        ('binary', OneHotEncoder(drop='if_binary'), binary_cat_features.columns.tolist()),
        ('cat', CatBoostEncoder(), other_cat_features.columns.tolist()),
        ('num', StandardScaler(), num_features.columns.tolist())
    ],
    remainder='drop',
    verbose_feature_names_out=False
)

# Создание пайплайна
pipeline = Pipeline(
    [
        ('preprocessor', preprocessor),
        ('model', model)
    ]
)

# Обучение пайплайна на обучающих данных
pipeline.fit(X_train, y_train)
