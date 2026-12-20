"""Editorial content of the home page.

The texts live in the model so the templates only describe the layout.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Stat:
    """A key figure shown in the "About" section."""

    value: str
    label: str


@dataclass(frozen=True)
class Feature:
    """One benefit of an offer, illustrated by an icon."""

    icon: str
    title: str
    text: str


@dataclass(frozen=True)
class Offer:
    """A commercial offer and its list of benefits."""

    anchor: str
    theme: str
    label: str
    title: str
    text: str
    features: tuple[Feature, ...]


@dataclass(frozen=True)
class FaqItem:
    """A question of the FAQ and its answer."""

    question: str
    answer: str


def get_stats() -> tuple[Stat, ...]:
    """Return the four key figures."""
    return (
        Stat("70 %", "Taux moyen d’occupation"),
        Stat("+1000", "Séjours gérés / an"),
        Stat("95 %", "Note moyenne des avis"),
        Stat("+8", "Années d’expérience"),
    )


def get_offers() -> tuple[Offer, ...]:
    """Return the two offers in display order."""
    guaranteed_rent = Offer(
        anchor="services",
        theme="green",
        label="Offre 1 — Loyer Garanti",
        title="Nous garantissons votre loyer, payé 20 % au-dessus du marché",
        text=(
            "Nous devenons votre locataire unique. Vous signez un bail d’un an "
            "(tacite reconduction, 2 mois de préavis) et percevez chaque mois un "
            "loyer 20 % supérieur au marché, que le logement soit occupé ou non. "
            "Revenu sécurisé, sans charges ni gestion."
        ),
        features=(
            Feature(
                "contract",
                "Bail sécurisé & surloyer garanti",
                "Contrat d’un an renouvelable. Nous devenons votre locataire et "
                "versons un loyer majoré d’environ 20 % par rapport au marché local.",
            ),
            Feature(
                "home",
                "Aucune charge à avancer",
                "Électricité, eau, wifi liées à l’occupation : vous percevez un "
                "loyer net, sans surprise ni régularisation à gérer.",
            ),
            Feature(
                "tools",
                "Remise en état avant exploitation",
                "État des lieux complet, tri du mobilier, petites réparations, "
                "optimisation des rangements. Un logement prêt à louer.",
            ),
            Feature(
                "checklist",
                "Mise au standard « Airbnb » & déco",
                "Aménagement et décoration : mobilier, linge, luminaires, "
                "accessoires. Le bien pensé comme une expérience.",
            ),
            Feature(
                "shield",
                "Protection & filtrage des voyageurs",
                "Filtrage des clients, règles strictes, contrôle de l’état du "
                "logement. Votre propriété reste protégée.",
            ),
        ),
    )
    shared_revenue = Offer(
        anchor="shared-revenue",
        theme="beige",
        label="Offre 2 — Gestion à revenu partagé",
        title="Nous gérons votre location saisonnière, vous conservez 75 % des revenus",
        text=(
            "Vous restez pleinement propriétaire-exploitant de votre bien. Contrat "
            "d’un an (tacite reconduction, 2 mois de préavis) ; nous gérons votre "
            "location sur les principales plateformes en échange de 25 % du revenu. "
            "Objectif : 70–80 % d’occupation."
        ),
        features=(
            Feature(
                "contract",
                "Mise en marché & visibilité maximale",
                "Annonce optimisée, shooting photo, rédaction des textes et "
                "diffusion sur Airbnb, Booking, VRBO et autres plateformes.",
            ),
            Feature(
                "home",
                "Gestion des réservations & des prix",
                "Calendrier, demandes, messages voyageurs et tarification "
                "dynamique. Objectif : maintenir 70–80 % d’occupation.",
            ),
            Feature(
                "tools",
                "Zéros charges morales",
                "Nous assurons la gestion locative complète, du filtrage des "
                "voyageurs à la coordination du personnel sur place.",
            ),
            Feature(
                "checklist",
                "Expérience client & fidélisation",
                "Check-in / check-out, accueil personnalisé, réponses rapides, "
                "suivi des avis et relance des meilleurs voyageurs.",
            ),
            Feature(
                "shield",
                "Entretien, intégrité du bien & litiges",
                "Ménages, petit entretien, filtrage des clients, respect de "
                "l’intégrité du bien et prise en charge des litiges.",
            ),
        ),
    )
    return (guaranteed_rent, shared_revenue)


def get_faq() -> tuple[FaqItem, ...]:
    """Return the questions of the FAQ with their answers."""
    return (
        FaqItem(
            "Comment fonctionne votre service de conciergerie Airbnb à Marrakech ?",
            "Nous prenons en charge toute la location courte durée de votre bien : "
            "choix de la formule, mise en ligne de l’annonce, accueil des "
            "voyageurs, ménage, puis un reporting régulier.",
        ),
        FaqItem(
            "Quelle est la différence entre vos deux offres "
            "(loyer garanti vs revenus partagés) ?",
            "En loyer garanti, nous devenons votre locataire unique et vous "
            "versons un loyer fixe. En revenus partagés, vous restez "
            "propriétaire-exploitant et nous percevons un pourcentage des revenus.",
        ),
        FaqItem(
            "Mon appartement est-il éligible à la location saisonnière à Marrakech ?",
            "Cela dépend du quartier, de l’état du logement et de son équipement. "
            "Nous réalisons un audit avant tout engagement.",
        ),
        FaqItem(
            "Qui s’occupe du ménage, du linge et des petits travaux ?",
            "Notre équipe locale coordonne le ménage, le linge et les petites "
            "réparations entre chaque séjour.",
        ),
        FaqItem(
            "Comment protégez-vous mon bien et gérez-vous les voyageurs ?",
            "Nous filtrons les voyageurs, appliquons un règlement intérieur, "
            "demandons une caution et contrôlons le logement après chaque séjour.",
        ),
        FaqItem(
            "Que se passe-t-il si le logement n’est pas loué ?",
            "En loyer garanti, le risque de vacance est pour nous : votre loyer "
            "est versé. En revenus partagés, vos revenus suivent l’occupation réelle.",
        ),
        FaqItem(
            "Je vis en France (ou à l’étranger), comment se passent les contrats "
            "et les paiements ?",
            "Tout se fait à distance : signature électronique du contrat, "
            "virement mensuel et échanges par téléphone ou visio.",
        ),
        FaqItem(
            "Quels sont vos frais de conciergerie et y a-t-il des coûts cachés ?",
            "Les frais sont fixés dans le contrat et les prestations sont listées "
            "à l’avance : aucun coût ajouté sans votre accord.",
        ),
    )
