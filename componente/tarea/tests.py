from django.test import TestCase, Client
from django.urls import reverse
from functools import reduce


class AnalizadorTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.url = reverse('analizador')

    def test_get_muestra_formulario(self):
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Analizador de Números')

    def test_post_resultados_correctos(self):
        response = self.client.post(self.url, {'numeros': '2, 4, 6, 8, 10'})
        ctx = response.context
        self.assertTrue(ctx['exito'])
        self.assertEqual(ctx['suma'], 30.0)
        self.assertEqual(ctx['promedio'], 6.0)
        self.assertEqual(ctx['mayor'], 10.0)
        self.assertEqual(ctx['menor'], 2.0)
        self.assertEqual(ctx['pares'], [2, 4, 6, 8, 10])
        self.assertEqual(ctx['impares'], [])

    def test_post_negativos(self):
        response = self.client.post(self.url, {'numeros': '-3, 0, 5'})
        ctx = response.context
        self.assertEqual(ctx['menor'], -3.0)
        self.assertEqual(ctx['mayor'], 5.0)

    def test_post_entrada_invalida(self):
        response = self.client.post(self.url, {'numeros': 'abc, xyz'})
        self.assertIn('error', response.context)

    def test_logica_reduce(self):
        numeros = [1.0, 2.0, 3.0, 4.0]
        producto = reduce(lambda a, b: a * b, numeros)
        self.assertEqual(producto, 24.0)
