"""Project held-out reviews into 3D with the model that the repo ships (review_pipeline.pkl)."""
import pandas as pd, numpy as np, joblib, json, warnings, sys, os; warnings.filterwarnings('ignore')
from sklearn.model_selection import train_test_split
from sklearn.decomposition import TruncatedSVD
R=sys.argv[1].rstrip('/')+'/'      # path to a clone of FAKE-REVIEW-DETECTION-SYSTEM
df=pd.read_csv(R+'dataset/amazon_reviews_2018.csv').rename(columns={'text_':'review'})
df['label']=df['label'].map({'OR':1,'CG':0}); df=df.dropna(subset=['review'])
Xtr,X,ytr,y=train_test_split(df.review.astype(str),df.label,test_size=.2,random_state=42,stratify=df.label)
p=joblib.load(R+'backend/model/results/review_pipeline.pkl'); print(type(p),[s[0] for s in p.steps])
V=p.named_steps['tfidf'].transform(X); clf=p.named_steps['clf']; d=clf.decision_function(V); pr=(d>0).astype(int)
print(len(df),len(X),'acc',(pr==y.values).mean(), pd.crosstab(y.values,pr))
Z=TruncatedSVD(3,random_state=1).fit_transform(V)
rs=np.random.RandomState(3); i=rs.choice(len(X),300,replace=False)
ok=(pr[i]==y.values[i]); print('sample wrong',(~ok).sum(), 'fake',(y.values[i]==0).sum())
q=lambda a:(np.argsort(np.argsort(a))/(len(a)-1)*2-1)
json.dump(dict(source=sys.argv[2],accuracy=round(float((pr==y.values).mean()),4),tested=len(X),score=np.round(d[i],3).tolist(),u=np.round(q(Z[i,1]),3).tolist(),v=np.round(q(Z[i,2]),3).tolist(),real=y.values[i].tolist(),pred=pr[i].tolist()),open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'reviews.json'),'w'))
print(np.percentile(d[i],[0,5,50,95,100]))
