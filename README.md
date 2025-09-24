# Demos apis Gemini.

Dentro de este repositorio podrás encontrar ejemplos funcionales de cada uno de los apis de gemini.

**Antes de comenzar necesitas:**
- **python instalado (3.13)**
- **Visual Studio Code**

Cómo usar:

- ## Obtener el API KEY de gemini
> **NOTA:** La mayoría de los apis se pueden usar con la versión gratuita pero es importante leer los límites en el siguiente enlace: https://ai.google.dev/gemini-api/docs/rate-limits

1. Para obtener el API KEY abrir el siguiente enlace e iniciar sesión con una cuenta de google:
https://aistudio.google.com/welcome

2. Al iniciar sesión podremos encontrar algó similar a lo siguiente: 

![alt text](./images/1.png)

3. En la barra izquierda buscar la opción **Get API Key** 

![alt text](./images/2.png)

4. Generar el api key usando la opción **+ Crear clave de API**

![alt text](./images/3.png)

> **NOTA:** Para generar un api key se necesita tener un proyecto dentro de google cloud, en el caso de no tenerlo visitar la siguiente página: https://developers.google.com/workspace/guides/create-project

5. El **API KEY** generado tendra una sintáxis similar a la siguiente: 

```bash
AIzafAcKeZtyatPxU2zhM942s_N22VnJXYk
```
6. Clonar el actual repositorio 

```bash
git clone <uri repository>
```

7. Modificar el nombre del archivo **.envtest** a **.env**

8. Dentro del archivo **.env** módifica la línea **GEMINI_API_KEY=<YOUR API KEY>** y módifica **<YOUR API KEY>** por tu api key obtenida del AI estudio. 

```bash
GEMINI_API_KEY=AIzafAcKeZtyatPxU2zhM942s_N22VnJXYk
```

9. Abrir una terminal dentro de la carpeta clonada en la ruta donde se encuentra en el archivo  **requirements.txt**, ejecutar el siguiente comando:

```bash
pip install -r requirements.txt
```

> **NOTA:** Para un mejor aislamiento de dependencias se puede crear un ambiente virtual. 

10. Dentro de la carpeta **apis** tenemos los siguientes demos: 

![alt text](./images/4.png)


11. Para poder probar cualquier demo sólo abrir una terminal y ejecutar el comando:

```bash 
python name_file.py
```

![alt text](./images/5.png)

12. Fin de tutorial :) (Si has llegado hasta aquí... entonces ya puedes poner API Specialist en tu curriculum :P)
