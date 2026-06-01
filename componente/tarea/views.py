from django.shortcuts import render
import re


def analizar_numeros(request):
    """Vista principal del Analizador de Números."""
    contexto = {}

    if request.method == 'POST':
        entrada = request.POST.get('numeros', '').strip()

        try:
            partes = re.split(r'[,\s\n]+', entrada)
            numeros = [float(p) for p in partes if p]

            if not numeros:
                raise ValueError("No se ingresaron números válidos.")

            suma = sum(numeros)
            promedio = suma / len(numeros)
            mayor = max(numeros)
            menor = min(numeros)

            enteros = [int(n) for n in numeros if n == int(n)]
            pares = list(filter(lambda x: x % 2 == 0, enteros))
            impares = list(filter(lambda x: x % 2 != 0, enteros))

            cuadrados = list(map(lambda x: (x, x ** 2), numeros))

            contexto = {
                'entrada': entrada,
                'numeros': numeros,
                'suma': suma,
                'promedio': round(promedio, 4),
                'mayor': mayor,
                'menor': menor,
                'pares': pares,
                'impares': impares,
                'cuadrados': cuadrados,
                'cantidad': len(numeros),
                'exito': True,
            }

        except ValueError as e:
            contexto = {
                'error': f'Error al procesar los números: {str(e)}. '
                         'Asegúrate de ingresar solo números separados por comas o espacios.',
                'entrada': entrada,
            }

    return render(request, 'analizador.html', contexto)


#pasar a urls.py