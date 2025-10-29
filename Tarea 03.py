import time
import threading
import queue

def sisd_implementation():
    print("=== SISD (Single Instruction, Single Data) ===")
    
    data = [i for i in range(1, 11)]
    results = []
    
    print(f"Datos de entrada: {data}")
    start_time = time.time()
    
    for value in data:
        result = value ** 2
        results.append(result)
        print(f"Procesando {value} -> {result}")
    
    end_time = time.time()
    
    print(f"Resultados: {results}")
    print(f"Tiempo de ejecucion: {end_time - start_time:.6f} segundos")
    return results

def simd_implementation():
    print("=== SIMD (Single Instruction, Multiple Data) ===")
    
    data = [i for i in range(1, 11)]
    results = []
    
    print(f"Datos de entrada: {data}")
    start_time = time.time()
    
    for value in data:
        result = value ** 2
        results.append(result)
    
    end_time = time.time()
    
    print(f"Resultados: {results}")
    print(f"Tiempo de ejecucion: {end_time - start_time:.6f} segundos")
    print("SIMD: Misma instruccion aplicada a todos los datos simultaneamente")
    return results

def mimd_worker(worker_id, data_queue, result_queue, instruction_type):
    while True:
        try:
            data = data_queue.get(timeout=1)
            
            if instruction_type == "square":
                result = data ** 2
            elif instruction_type == "multiply":
                result = data * 10
            elif instruction_type == "cube":
                result = data ** 3
            elif instruction_type == "add":
                result = data + 100
            
            result_queue.put((worker_id, data, result, instruction_type))
            print(f"Worker {worker_id}: {data} -> {result} (operacion: {instruction_type})")
            
            data_queue.task_done()
            
        except queue.Empty:
            break

def mimd_implementation():
    print("=== MIMD (Multiple Instruction, Multiple Data) ===")
    
    data = [i for i in range(1, 21)]
    
    data_queue = queue.Queue()
    result_queue = queue.Queue()
    
    for value in data:
        data_queue.put(value)
    
    print(f"Datos de entrada: {data}")
    
    start_time = time.time()
    
    workers = []
    instruction_types = ["square", "multiply", "cube", "add"]
    
    for i, instr_type in enumerate(instruction_types):
        worker = threading.Thread(
            target=mimd_worker,
            args=(f"Worker-{i+1}", data_queue, result_queue, instr_type)
        )
        workers.append(worker)
        worker.start()
    
    data_queue.join()
    
    end_time = time.time()
    
    results = []
    while not result_queue.empty():
        result_item = result_queue.get()
        results.append(result_item)
    
    print(f"\nResumen MIMD:")
    print(f"Tiempo de ejecucion: {end_time - start_time:.6f} segundos")
    print(f"Workers activos: {len(workers)}")
    
    print("\nDistribucion por worker:")
    worker_stats = {}
    for worker_id, original_data, result, operation in results:
        if worker_id not in worker_stats:
            worker_stats[worker_id] = []
        worker_stats[worker_id].append((original_data, result, operation))
    
    for worker_id, processed_data in worker_stats.items():
        print(f"{worker_id}: {len(processed_data)} elementos")
        for data_item in processed_data:
            print(f"  {data_item[0]} -> {data_item[1]} ({data_item[2]})")
    
    return results

def compare_models():
    print("=" * 60)
    print("COMPARACION DE MODELOS DE FLYNN")
    print("=" * 60)
    
    print("\nEjecutando SISD...")
    sisd_start = time.time()
    sisd_data = sisd_implementation()
    sisd_time = time.time() - sisd_start
    
    print("\nEjecutando SIMD...")
    simd_start = time.time()
    simd_data = simd_implementation()
    simd_time = time.time() - simd_start
    
    print("\nEjecutando MIMD...")
    mimd_start = time.time()
    mimd_data = mimd_implementation()
    mimd_time = time.time() - mimd_start
    
    print("\n" + "=" * 80)
    print("TABLA COMPARATIVA")
    print("=" * 80)
    print(f"{'Modelo':<15} {'Tiempo (s)':<12} {'Elementos':<12} {'Descripcion'}")
    print("-" * 80)
    print(f"{'SISD':<15} {sisd_time:<12.6f} {len(sisd_data):<12} Procesamiento secuencial individual")
    print(f"{'SIMD':<15} {simd_time:<12.6f} {len(simd_data):<12} Una instruccion multiples datos")
    print(f"{'MIMD':<15} {mimd_time:<12.6f} {len(mimd_data):<12} Multiples instrucciones multiples datos")
    
    print("\n" + "=" * 80)
    print("RESUMEN EJECUTIVO")
    print("=" * 80)
    print("SISD: Un solo flujo de instrucciones opera sobre un solo flujo de datos")
    print("SIMD: Un solo flujo de instrucciones opera sobre multiples flujos de datos")
    print("MIMD: Multiples flujos de instrucciones operan sobre multiples flujos de datos")

def main():
    print("PROYECTO: SIMULACION DE MODELOS DE COMPUTACION PARALELA")
    print("BASADO EN LA TAXONOMIA DE FLYNN")
    print("=" * 60)
    
    while True:
        print("\nSeleccione una opcion:")
        print("1. Ejecutar modelo SISD")
        print("2. Ejecutar modelo SIMD")
        print("3. Ejecutar modelo MIMD")
        print("4. Ejecutar comparacion completa")
        print("5. Salir")
        
        choice = input("\nIngrese su eleccion (1-5): ").strip()
        
        if choice == '1':
            sisd_implementation()
        elif choice == '2':
            simd_implementation()
        elif choice == '3':
            mimd_implementation()
        elif choice == '4':
            compare_models()
        elif choice == '5':
            print("Finalizando programa...")
            break
        else:
            print("Opcion no valida. Por favor, ingrese 1-5.")

if __name__ == "__main__":
    main()