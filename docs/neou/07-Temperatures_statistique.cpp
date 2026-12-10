// TP7 C++ : tableau de températures et statistiques
#include <iostream>
#include <math.h>

#define NOMBRE_RELEVE 12   // une température par mois pendant un an

// Q2 : saisit n températures au clavier et les range dans tab_temp
void relever_temp(float *tab_temp, int n)
{
    std::cout << "Saisissez les températures relevées sur une année. \n";
    for (int i = 0; i < n; i++)
    {
        std::cout << "Relevez la température du mois " << i + 1 << " : ";
        std::cin >> tab_temp[i];
    }
}

// Q3 : affiche les températures stockées dans le tableau
void afficher_temp(float *tab_temp, int nb_releve)
{
    std::cout << "Températures relevées :\n";
    for (int i = 0; i < nb_releve; i++)
    {
        std::cout << "Mois " << i + 1 << " : " << tab_temp[i] << " °C\n";
    }
}

// Q4 : renvoie la moyenne des n valeurs du tableau
float calculer_moy(float *tab_donnee, int n)
{
    float somme = 0;
    for (int i = 0; i < n; i++)
    {
        somme = somme + tab_donnee[i];
    }
    return somme / n;
}

// Q5 : renvoie la variance (moyenne des carrés des écarts à la moyenne)
float calculer_variance(float *tab_donnee, int nb)
{
    float moy = calculer_moy(tab_donnee, nb);
    float somme = 0;
    for (int i = 0; i < nb; i++)
    {
        somme = somme + pow(tab_donnee[i] - moy, 2);
    }
    return somme / nb;
}

// Q6 : renvoie l'écart-type (racine carrée de la variance)
float calculer_ecart_type(float *tab_donnee, int n)
{
    float moy = calculer_moy(tab_donnee, n);           // la moyenne des données
    float variance = calculer_variance(tab_donnee, n);  // la variance (calculée autour de moy)
    if (n == 0 || moy != moy)                           // tableau vide ou moyenne invalide
        return 0;
    return sqrt(variance);
}

int main()
{
    float tab_tc[NOMBRE_RELEVE];   // températures en degré Celsius

    relever_temp(tab_tc, NOMBRE_RELEVE);
    afficher_temp(tab_tc, NOMBRE_RELEVE);

    std::cout << "Température moyenne : " << calculer_moy(tab_tc, NOMBRE_RELEVE) << " °C\n";
    std::cout << "Variance : " << calculer_variance(tab_tc, NOMBRE_RELEVE) << "\n";
    std::cout << "Écart-type : " << calculer_ecart_type(tab_tc, NOMBRE_RELEVE) << " °C\n";

    return 0;
}
