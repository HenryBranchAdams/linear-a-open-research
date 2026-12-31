"""Independent concordance for Finlayson et al. 2021, doi:10.1016/j.jas.2021.105490.
Table 1, p.4 in the accessible text (see notes.md) supplies inventory, Wa, sign, shape.
GORILA V, Concordance générale (printed pages in column g5_page), supplies a separate
inventory/Wa check and the attributed hand if present. GORILA II supplies sign and face.
The links are the named comparisons of §§3.2–3.5, not independent observations.
"""
from pathlib import Path
from math import comb
import pandas as pd
from inventories import inventories

# Inventory keys with HMs suppressed, V page, V hand, II plate page.
# Form codes are GORILA II equivalents to the descriptions in Table 1.
rows=[
# fig-set, key, Wa, online table sign, form, open-end flag, V page, hand, II plate
(1,'455/3',1241,'81','am.',0,91,69,25),
(1,'455/5',1243,'81','am.',0,91,69,25),
(1,'455/10',1248,'81','am.',0,92,69,25),
(1,'455/15',1545,'81','am.',0,97,84,45),
(1,'456/5',1413,'77','am.',0,95,None,37),
(2,'452/5',1517,'81','cône',0,97,87,44),
(2,'452/25',1537,'81','b.d.f.',0,97,85,45),
(2,'452/30',1226,'81','cône',0,91,None,24),
(2,'452/32',1228,'81','cône',0,91,None,24),
(2,'454/11',1073,'02','cône',0,88,None,12),
(2,'RMP 71967',1512,'81','b.d.f.',0,97,86,43),
*[(3,'434/'+str(i),None,None,'gable upright',0,None,None,None) for i in (1,2,4,5,7,28)],
(4,'441/5',1036,'02','b.d.f.',1,88,None,10),
(4,'441/6',1037,'02','b.d.f.',1,88,None,10),
(4,'441/18',1049,'02','b.d.f.',0,88,None,11),
(4,'441/20',1051,'02','b.d.f.',0,88,None,11),
(4,'443/13',1189,'81','b.d.f.',1,90,68,21),
# Fig.13 and §3.5 give this other key. It is not a separate specimen counted in this study.
(4,'441/13',1044,None,'b.d.f.',None,88,None,11)]
sm={1:(70,79),2:(101,95),3:(20,118),4:(11,125)}
def objects(d):
    obj=[]
    for sn,key,wa,tab,genre,open_,v,hand,ii in rows:
        cms,levi=sm[sn]; sig=face=None
        if wa:
            r=d.loc[wa]
            sig,face=r.AB,r.face
            assert (levi,genre)==(r.Levi,r.genre)
            assert r.inventory==('P9' if key.startswith('RMP') else 'HM'+key.split('/')[0])
        obj.append([sn,cms,levi,key,key!='441/13',wa,tab,sig,genre,face,open_,v,hand,ii])
    result=pd.DataFrame(obj,columns=['study_seal','CMS_II_6','Levi','HMs_or_RMP','in_online_table','Wa','online_table_AB','g2_AB','genre','g2_face','table_open_end_flag','g5_page','g5_hand','g2_page']).convert_dtypes()
    assert result.in_online_table.sum()==22
    assert (result.online_table_AB!=result.g2_AB).sum()==6
    return result.set_index('HMs_or_RMP',drop=False)

edges=[
('452/5','452/30','possible residue','§3.3 p.8','Similar pit positions. The /5 cast aligns poorly. Fig.11 caption has 425.5.'),
('441/6','441/18','possible residue','§3.5 p.8','Similar pit positions. Both poorly capture the slender figure. Only /6 flagged open.'),
('434/1',None,'single pit','§3.4 p.8','No other pit in this set.'),
('455/10','455/15','alignment','§3.2 p.7 Fig.10','Strong in all views. /10 has the fullest visible seal area and aligns well with others too.'),
('452/30','452/32','alignment','§3.3 pp.7–8 Fig.11','Best in group. Both cones.'),
('452/25','RMP 71967','alignment','§3.3 pp.7–8 Fig.11','Next closest. Both pyramid backs.'),
('434/1','434/2','alignment','§3.4 pp.8–9 Fig.12','Within similar subgroup, uninscribed.'),
('434/1','434/4','subgroup','§3.4 p.8','Within similar subgroup, uninscribed. No separate ranking for this dyad.'),
('434/2','434/4','alignment','§3.4 pp.8–9 Fig.12','Strongest in group, uninscribed.'),
('441/5','441/20','alignment','§3.5 p.8','Strongest in group across all views. Only /5 flagged open.'),
('441/5','441/13','ambiguous identity A','§3.5 p.8 Fig.13 p.9','Warped and Quiver. Literal text and caption. Quarantine.'),
('441/5','443/13','ambiguous identity B','§3.5 p.8 Fig.13 p.9 vs Table 1 p.4','Same comparison if Table 1 identifies intended specimen. Quarantine.')]
def links(obj,d):
    out=[]
    for i,j,kind,loc,caution in edges:
        a=obj.loc[i]; b=obj.loc[j] if j else None
        if j: assert a.Levi==b.Levi
        if pd.isna(a.g2_AB):
            ss=tt=n=k=None
        else:
            ss='same' if a.g2_AB==b.g2_AB else 'different'
            tt=None if pd.isna(b.online_table_AB) else 'same' if a.online_table_AB==b.online_table_AB else 'different'
            # Descriptive comparator, not a test on a selected sample.
            assert a.genre==b.genre
            marks=d.loc[(d.Levi==a.Levi)&(d.genre==a.genre),'AB']
            n=comb(len(marks),2); k=sum(comb(c,2) for c in marks.value_counts())
        out.append([a.study_seal,i,j,kind,loc,ss,tt,k,n,caution])
    return pd.DataFrame(out,columns=['study_seal','key1','key2','connection','source','g2_agreement','online_table_agreement','same_pairs_g2_die_genre','possible_pairs_g2_die_genre','comment']).convert_dtypes()

if __name__=='__main__':
    d=inventories().set_index('Wa')
    obj=objects(d); pairs=links(obj,d)
    for arr,suffix in ((obj,'objects'),(pairs,'links')):
        arr.to_csv(Path(__file__).with_name('finlayson_'+suffix+'.csv'),index=False)
        print(arr.to_string(index=False))
