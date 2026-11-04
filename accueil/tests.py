from django.test import TestCase
from django.urls import reverse


class PagesAccueilTests(TestCase):
    def test_page_accueil_est_accessible_a_son_adresse(self):
        response = self.client.get(reverse('accueil:accueil_page'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Bienvenue à Fanaye')

    def test_page_accueil_affiche_le_village_et_les_images(self):
        response = self.client.get(reverse('accueil:accueil'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Fanaye')
        self.assertContains(response, '<img', count=4, html=False)

    def test_page_a_propos_est_accessible(self):
        response = self.client.get(reverse('accueil:a_propos'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'À propos de Fanaye')

    def test_page_contact_est_accessible_et_liee_au_menu(self):
        response = self.client.get(reverse('accueil:contact'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Contacter Fanaye')
        self.assertContains(response, reverse('accueil:contact'))

    def test_page_galerie_est_accessible_et_liee_au_menu(self):
        response = self.client.get(reverse('accueil:galerie'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Galerie de Fanaye')
        self.assertContains(response, '<img', count=6, html=False)
        self.assertContains(response, reverse('accueil:galerie'))
