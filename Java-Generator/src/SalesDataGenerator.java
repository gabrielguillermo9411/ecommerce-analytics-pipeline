/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */

/**
 *
 * @author gabol
 */
import java.io.File;
import java.io.FileWriter;
import java.io.IOException;
import java.util.Locale;
import java.util.Random;

public class SalesDataGenerator {
    public static void main(String[] args) {
        String[] productos = {
            "Laptop Pro",
            "Mouse Inalambrico",
            "Teclado Mecanico",
            "Monitor 24",
            "Audifonos BT"
        };
        double[] precios = {1200.0, 25.5, 80.0, 210.0, 65.0};
        String[] regiones = {"Norte", "Sur", "Centro", "Occidente", ""};

        Random rand = new Random(42);
        // Al ejecutar desde NetBeans, el directorio de trabajo es ecommerce-analytics-pipeline/java-generator
        String rutaSalida = "../data/raw/ventas_sucias.csv";

        File archivoSalida = new File(rutaSalida);
        if (archivoSalida.getParentFile() != null) {
            archivoSalida.getParentFile().mkdirs();
        }

        try (FileWriter writer = new FileWriter(archivoSalida)) {
            writer.append("ID_Venta,Fecha,Producto,Cantidad,Precio_Unitario,Region\n");

            for (int i = 1; i <= 5000; i++) {
                int idxProd = rand.nextInt(productos.length);
                int cantidad = (rand.nextInt(10) == 0) ? (rand.nextInt(3) - 1) : (rand.nextInt(5) + 1);
                String region = regiones[rand.nextInt(regiones.length)];

                int mes = rand.nextInt(12) + 1;
                int dia = rand.nextInt(28) + 1;
                String fecha = String.format("2026-%02d-%02d", mes, dia);

                writer.append(String.format(Locale.US, "%d,%s,%s,%d,%.2f,%s\n",
                        i, fecha, productos[idxProd], cantidad, precios[idxProd], region));
            }

            System.out.println("Archivo generado en: " + archivoSalida.getAbsolutePath());
        } catch (IOException e) {
            System.err.println("Error al escribir el archivo CSV: " + e.getMessage());
        }
    }
}
