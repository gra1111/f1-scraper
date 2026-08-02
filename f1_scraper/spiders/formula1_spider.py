import os
import scrapy
import pandas as pd
from io import StringIO


class F1SpiderSimple(scrapy.Spider):
    name = "formula1_spider"

    # generamos las URLs desde 2019 hasta 2024
    start_urls = [
        f"https://en.wikipedia.org/wiki/{year}_Formula_One_World_Championship"
        for year in range(2019, 2025)
    ]

    def parse(self, response):
        """
        -obtenemos el año de la URL
        -creamos la carpeta de ese año
        -buscamos todos los enlaces con titulo Report
        -extraemos el nombre del GP 
           y hacemos Request a su página para obtener la tabla dentro de ese enlace
        """
        year = response.url.split('/')[-1].split('_')[0]

        # creamos la carpeta del año si no existe
        if not os.path.exists(year):
            os.makedirs(year)

        # buscar todos los enlaces con titulo Report
        report_links = response.xpath("//a[text()='Report']")

        # para cada enlace obtenemos el link y el nombre del GP
        for link in report_links:
            href = link.xpath("./@href").get()

            row = link.xpath("./ancestor::tr[1]")
            # cogemos el nombre de la carrera teniendo en cuenta el formato del html visto con inspect en la pagina de wikipedia
            nombre_gp = row.xpath(
                "./td[1]//a[contains(@title, 'Grand Prix')]/@title").get()
            nombre_gp = nombre_gp.strip()

            # construimos la url
            url_completa = response.urljoin(href)

            # hacemos el request a la pagina del report (usamos otro parse para la respuesta del report(parse_report))
            yield scrapy.Request(
                url=url_completa,
                callback=self.parse_report,
                meta={
                    "year": year,
                    "gp_name": nombre_gp
                }
            )

    def parse_report(self, response):
        """
        busca la tabla de dentro del report de la carrera para determinado año y guarda un .csv para dicha carrera
        """

        year = response.meta.get("year")
        gp_name = response.meta.get("gp_name")

        # extraemos todas las tablas
        # usamos StringIo para evitar warnings
        dfs_todos = pd.read_html(StringIO(response.text))

        df_final = None
        for df in dfs_todos:
            if not df.empty:
                columnas = [str(c) for c in df.columns]
                # buscamos el df que tenga la columna Laps (esa es la tabla que nos interesa)
                if "Laps" in columnas or "Grid" in columnas:
                    df_final = df

        # eliminamos las filas que no queremos del dataframe ,es dceir, las dos ultimas, si las hay
        if (
            "Fastest lap" in df_final.iloc[-1].to_string() or "Source" in df_final.iloc[-1].to_string() or
            "Fastest lap" in df_final.iloc[-2].to_string(
            ) or "Source" in df_final.iloc[-2].to_string()
        ):
            df_final = df_final.iloc[:-2]

        # limpiamos el nombre de la carrera para que tenga el formato correcto y guardamos el csv
        gp_name_clean = gp_name.replace(
            "/", "_").replace("\\", "_").replace(" ", "_")
        filename = f"{year}/{gp_name_clean}.csv"
        df_final.to_csv(filename, index=False, encoding="utf-8")
