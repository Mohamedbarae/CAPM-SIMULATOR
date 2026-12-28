
from math import sqrt
import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

actions=['MSFT' ,'WMT','BAC','CAT']            # Tickers des actifs choisis 
marché = '^SP500TR'                            # Ticker de l'indice      
actif_sans_risque = ['^IRX']                   # Tickers des bons de trésors américains à 3 mois 
P=actions + [marché]


def attribution_noms(actifs):
    noms=[]
    for actif in actifs :
        t=yf.Ticker(actif)  
        nom =t.info.get('shortName')
        noms.append(nom)
    
    print(noms)
    return noms

#=========================================== PARTIE 1 : ANALYSE DES ACTIONS ET DU MARCHÉ =================================================================================


# Téléchargement des cours boursiers ajustés (aux dividendes et aux splits) des actions : Microsoft , Walmart , Bank of America , Caterpillar et de l'indice S&P 500 Total Return .
def télécharger_et_afficher_les_données (actifs_et_marché):

    cours=yf.download(actifs_et_marché,period='5y',interval='1mo',auto_adjust='True')

    df=cours['Close'].round(2)
    print('=========== COURS AJUSTÉS AUX DIVIDENDES ET AUX SPLITS :========')
    print(df.to_string())
    return df


def calculer_les_rendements_mensuels(df):
    rendements=df.pct_change().dropna()
    print('\n=============RENDEMENTS MENSUELS EN % :==========')
        
    print(rendements.round(2)*100)

    return rendements

 
def calculer_les_moyennes_et_volatilités(rendements):
    moyennes=rendements.mean()
    volatilités =rendements.std()
    

    return moyennes,volatilités





def annualiser_stats(moyennes,volatilités):
    moyennes_annualisées = (1+moyennes)**12-1
    print('=========== RENTABILITÉS ANNUALISÉES EN % :========')
    print(moyennes_annualisées.round(2)*100)


    volatilités_annualisées=volatilités*sqrt(12)
    print('============ VOLATILITÉS ANNUALISÉES EN % :========')
    print(volatilités_annualisées.round(2)*100)
    return moyennes_annualisées,volatilités_annualisées

def importer_et_calculer_le_taux_sans_risque(sr:list):
    rf =yf.download(sr,period='5y',interval='1mo')
    irx=(rf['Close'])

    rf=(irx.mean().iloc[0])/100
    print('Le taux sans risque est de:' ,round(rf,2)*100, '%')
    return rf

def calculer_les_betas(rendements,actifs:list,marché:str):
    market = rendements[marché]
    BETAS={}
    for actif in actifs:
        beta = rendements[actif].cov(market) / market.var()
        print('Le bêta de l action ',actif,'est : ',round(beta,2))
        BETAS.update({actif:beta})

    
    return BETAS








# RENTABILITÉS ESPÉRÉES PAR LE MEDAF :

# cette fonction  retourne aussi la rentabilité de l'indice choisi ----> Rm
def calculer_les_rentabilités_espérées_par_le_MEDAF(rf, BETA, moyennes,actifs:list,marché:str):     

    Medafs=[]
    
    Rm=moyennes[marché]
    print('============ RENTABILITÉS ESPERÉES SELON LE MEDAF : :=========')
    for actif in  actifs :
        R = (rf+BETA[actif]*(Rm-rf))
        Ra=round(R,2)
        print('La rentabilité espérée de l actif ',actif,'est : ',Ra*100 ,'%')
        Medafs.append(R)
    return Medafs , Rm


 


def calculer_les_ratios_de_sharpe(moyennes, volatilités, rf,actifs:list):
    Ratios_sharpe=[]
    print('\n============ RATIOS DE SHARPE :=========')
    for actif in  actifs :
        S = (moyennes[actif] - rf)/ (volatilités[actif])
        Sa=round(S,2)
        print('Le ratio de sharpe de ',actif,'est : ',Sa )
        Ratios_sharpe.append(S)
    return Ratios_sharpe


def calculer_les_Alphas_de_Jensen(Medafs: list, moyennes: dict,actifs:list):
    Alphas=[]
    print('\n============ ALPHAS DE JENSEN :=========')
    for actif in  actifs :
        A = moyennes[actif] - Medafs[actifs.index(actif)]
        Aa=round(A,2)
        print('L alpha de Jensen de ',actif,'est : ',Aa )
        Alphas.append(A)
    return Alphas






# Simulations monte carlo pour avoir la meilleure pondération maximisant le ratio de sharpe :

def simulation_portefeuilles(rendements, moyennes_annualisées, rf,n,actifs:list):

    matrice_cov = rendements[actifs].cov() * 12                         # annualisation de la matrice de covariance
    resultats = []

    for i in range(n):

        poids = np.random.random(len(actifs))
        poids = poids / poids.sum()                                             # normalisation des poids

        rendement = sum(poids * moyennes_annualisées[actifs])
        volatilite = sqrt(poids.T @ matrice_cov @ poids)

        sharpe = (rendement - rf) / volatilite

        resultats.append([rendement, volatilite, sharpe, *poids])
    colonnes = (["Rentabilité", "Volatilité", "Sharpe"]+ actifs)

    RES=pd.DataFrame(resultats,columns=colonnes)
    return RES





#=================================== AXE 2 : PORTEFEUILLE OPTIMAL ===================================================================


def stats_du_portefeuille_optimal (portefeuille_optimal):
    rentabilité_moyenne=portefeuille_optimal.loc['Rentabilité']
    volatilité_moyenne=portefeuille_optimal.loc['Volatilité']

    return rentabilité_moyenne , volatilité_moyenne

def calculer_rendements_historiques_portefeuille(rendements,portefeuille_optimal,actifs:list):
    rendement_portefeuille = 0
    for actif in actifs :
        Rh=rendements[actif]*portefeuille_optimal.loc[actif]
        rendement_portefeuille+=Rh
    

    return rendement_portefeuille

def beta_et_medaf_portefeuille_optimal(BETA,portefeuille_optimal:pd.Series,Rm,rf,actifs:list):
    beta_p=0
    for actif in actifs :
        poids_actif=portefeuille_optimal.loc[actif]
        b=poids_actif*BETA[actif]
        beta_p+=b
    medaf_p=rf+beta_p*(Rm-rf)
    return beta_p , medaf_p

def alpha_jensen_portefeuille_optimal(rentabilité_moyenne_portefeuille,medaf_p):
    a=rentabilité_moyenne_portefeuille-medaf_p
    return a




noms_actifs=attribution_noms(actions)
df =télécharger_et_afficher_les_données(P)
rendements =calculer_les_rendements_mensuels(df)
moyennes,volatilités =calculer_les_moyennes_et_volatilités(rendements)
moyennes_annualisées , volatilités_annualisées=annualiser_stats(moyennes,volatilités)
rf =importer_et_calculer_le_taux_sans_risque(actif_sans_risque)
BETAS =calculer_les_betas(rendements, actions, marché)
Medafs , Rm =calculer_les_rentabilités_espérées_par_le_MEDAF(rf,BETAS, moyennes_annualisées, actions, marché)
Ratios_sharpe =calculer_les_ratios_de_sharpe(moyennes_annualisées, volatilités_annualisées, rf,actions,)
Alphas =calculer_les_Alphas_de_Jensen(Medafs, moyennes_annualisées,actions)
simulations = simulation_portefeuilles(rendements, moyennes_annualisées, rf, 10000, actions)


#==========================================  PORTEFEUILLE OPTIMAL ==============================================================
print('=========== PORTEFEUILLE OPTIMAL :========\n')
portefeuille_optimal = simulations.loc[simulations["Sharpe"].idxmax()].round(2)
print(portefeuille_optimal)


# Téléchargement du fichier excel contenant le portefeuille optimal
portefeuille_optimal.to_excel('Portefeuille optimal.xlsx')

rentabilté_moyenne_portefeuille ,volatilité_moyenne_portefeuille = stats_du_portefeuille_optimal(portefeuille_optimal)
rendements_historiques = calculer_rendements_historiques_portefeuille(rendements,portefeuille_optimal,actions)
beta_p , medaf_p = beta_et_medaf_portefeuille_optimal(BETAS, portefeuille_optimal, Rm, rf,actions)
alpha_jensen_p = alpha_jensen_portefeuille_optimal(rentabilté_moyenne_portefeuille, medaf_p)



# ==========================================   PARTIE 3 : VISUALISATION GRAPHIQUE DES RESULTATS ==========================================

def visuel_sml(ax):

    betas = [BETAS[a] for a in actions]
    rendements_actifs = [moyennes_annualisées[a] for a in actions]
    beta_max = max(max(betas), beta_p) + 0.5
    beta_sml = np.linspace(0, beta_max, 200)
    sml = rf + beta_sml * (Rm - rf)

    
    ax.plot(
        beta_sml,
        sml,
        color="black",
        linewidth=2,
        label="SML")

    scatter = ax.scatter(
        betas,
        rendements_actifs,
        c=Alphas,
        cmap="RdYlGn",
        s=250,
        edgecolors="black"
    )

    x = beta_max * 0.75
    y = rf + x * (Rm - rf)

    ax.annotate(
        "Sous-évaluées",
        xy=(x, y + 0.05),
        color="green",
        fontweight="bold",
        ha="center",
        va="center"
    )

    ax.annotate(
        "Surévaluées",
        xy=(x, y - 0.05),
        color="darkred",
        fontweight="bold",
        ha="center",
        va="center",
    )


    for nom, beta, rendement in zip(noms_actifs,betas,rendements_actifs):

        ax.annotate(
            nom,
            (beta, rendement),
            xytext=(5,5),
            textcoords="offset points")

    ax.scatter(
        beta_p,
        rentabilté_moyenne_portefeuille,
        marker="*",
        s=400,
        color="red",
        edgecolor="black",
        label="Portefeuille optimal")

    ax.scatter(
        0,
        rf,
        marker="s",
        color="blue",
        s=120,
        label="Rf")

    ax.scatter(
        1,
        Rm,
        marker="D",
        color="purple",
        s=120,
        label="S&P 500 TR")

    ax.set_title("Security Market Line")
    ax.set_xlabel("Bêta")
    ax.set_ylabel("Rentabilité")
    ax.grid(True)
    ax.legend()
    cbar = ax.figure.colorbar(scatter,ax=ax)
    cbar.set_label("Alpha de Jensen")


# ==========================================

def visuel_rendements_cumules(ax):

    couleurs = [
        "#0078D7",
        "#2E8B57",
        "#DAA520",
        "#FF8C00"]

    for action, nom, couleur in zip(
        actions,
        noms_actifs,
        couleurs):

        perf = ((1 + rendements[action]).cumprod()* 100)

        ax.plot(
            perf.index,
            perf,
            color=couleur,
            linewidth=2,
            label=nom)

    perf_portefeuille = ((1 + rendements_historiques).cumprod()* 100)

    ax.plot(
        perf_portefeuille.index,
        perf_portefeuille,
        color="red",
        linewidth=3,
        label="Portefeuille optimal")

    perf_marche = ((1 + rendements["^SP500TR"]).cumprod()* 100)

    ax.plot(
        perf_marche.index,
        perf_marche,
        color="black",
        linewidth=3,
        label="S&P 500 TR")

    ax.set_title("Croissance de 100$ investis")

    ax.set_ylabel("Valeur du portefeuille")

    ax.tick_params(axis="x",rotation=45)

    ax.grid(True)

    ax.legend()


# ==========================================

def visuel_monte_carlo(ax):

    
    #Nuage Monte-Carlo
    
    scatter = ax.scatter(
        simulations["Volatilité"],
        simulations["Rentabilité"],
        c=simulations["Sharpe"],
        cmap="viridis",
        alpha=0.55,
        s=30,
        edgecolors="none")

   
    # Portefeuille optimal
  
    volatilité_moyenne = portefeuille_optimal["Volatilité"]
    rentabilité_moyenne = portefeuille_optimal["Rentabilité"]

    ax.scatter(
        volatilité_moyenne,
        rentabilité_moyenne,
        marker="*",
        s=200,
        color="red",
        edgecolor="black",
        linewidth=1.5,
        zorder=10,
        label="Portefeuille optimal")

   
    # S&P 500
    
    volatilité_marché = volatilités_annualisées["^SP500TR"]
    rendement_moyen_marché = moyennes_annualisées["^SP500TR"]

    ax.scatter(
        volatilité_marché,
        rendement_moyen_marché,
        marker="D",
        color="black",
        s=180,
        zorder=9,
        label="S&P 500 TR")

   
    # CML
    
    pente = (rentabilité_moyenne - rf) / volatilité_moyenne

    volatilités_cml = np.linspace(
        simulations["Volatilité"].min() * 0.90,
        simulations["Volatilité"].max() * 1.05,
        200)

    cml = rf + pente * volatilités_cml

    ax.plot(
        volatilités_cml,
        cml,
        color="crimson",
        linestyle="--",
        linewidth=2,
        label="CML")

    
    # Zoom et ajustement des axes :
   
    x_min = min(simulations["Volatilité"].min(),volatilité_marché,volatilité_moyenne)
    x_max = max(simulations["Volatilité"].max(),volatilité_marché,volatilité_moyenne)
    y_min = min(simulations["Rentabilité"].min(),rendement_moyen_marché,rentabilité_moyenne)
    y_max = max(simulations["Rentabilité"].max(),rendement_moyen_marché,rentabilité_moyenne)

    marge_x = (x_max - x_min) * 0.08
    marge_y = (y_max - y_min) * 0.08

    ax.set_xlim(x_min - marge_x,x_max + marge_x)

    ax.set_ylim(y_min - marge_y,y_max + marge_y)

   
    # Habillage
    
    ax.set_title( "10 000 portefeuilles simulés",fontsize=14,pad=10)
    ax.set_xlabel("Volatilité",fontsize=11)
    ax.set_ylabel("Rentabilité",fontsize=11)
    ax.grid(True,linestyle="-",linewidth=0.6,alpha=0.35)
    ax.legend(loc="upper left",frameon=True)

    
    # Barre de couleur
    cbar = ax.figure.colorbar(
        scatter,
        ax=ax)

    cbar.set_label("Ratio de Sharpe")


def dashboard():
    fig, axes = plt.subplots(nrows=1,ncols=3,figsize=(24,8),constrained_layout=True)
    visuel_sml(axes[0])
    visuel_rendements_cumules(axes[1])
    visuel_monte_carlo(axes[2])
    fig.suptitle("Dashboard de simulation CAPM",fontsize=18,fontweight="bold")
    plt.show()


# EXECUTION
dashboard()
