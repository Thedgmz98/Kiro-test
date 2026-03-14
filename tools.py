# tools.py
from strands import tool
import json

@tool
def estimar_costo_lambda(
    invocaciones_mes: int,
    duracion_ms: int,
    memoria_mb: int
) -> str:
    """
    Estima el costo mensual de AWS Lambda.
    Primer millón de invocaciones es gratuito.
    
    Args:
        invocaciones_mes: número total de invocaciones por mes
        duracion_ms: duración promedio de cada invocación en milisegundos
        memoria_mb: memoria asignada a la función Lambda en MB (128 a 10240)
    """
    costo_por_solicitud = 0.0000002
    gb_seg = (memoria_mb / 1024) * (duracion_ms / 1000) * invocaciones_mes
    costo_computo = gb_seg * 0.0000166667
    
    invocaciones_facturables = max(0, invocaciones_mes - 1_000_000)
    costo_solicitudes = invocaciones_facturables * costo_por_solicitud
    
    total = costo_computo + costo_solicitudes
    
    return json.dumps({
        'invocaciones': invocaciones_mes,
        'gb_segundos': round(gb_seg, 2),
        'costo_computo_usd': round(costo_computo, 4),
        'costo_solicitudes_usd': round(costo_solicitudes, 4),
        'total_estimado_usd': round(total, 4),
        'nota': 'El primer millón de invocaciones es gratuito cada mes'
    }, indent=2, ensure_ascii=False)


@tool
def recomendar_arquitectura(caso_uso: str) -> str:
    """
    Recomienda una arquitectura AWS para un caso de uso específico.
    
    Args:
        caso_uso: tipo de aplicación. Opciones: api_rest, streaming,
                  ml_inference, static_web, batch
    """
    arquitecturas = {
        'api_rest': 'API Gateway + Lambda + DynamoDB + Cognito (auth)',
        'streaming': 'Kinesis Data Streams + Lambda + S3 + Athena',
        'ml_inference': 'API Gateway + Lambda + Bedrock / SageMaker Endpoint',
        'static_web': 'S3 + CloudFront + Route53 + ACM (certificado SSL)',
        'batch': 'S3 (trigger) + Lambda o AWS Batch + DynamoDB + SNS',
    }
    
    clave = caso_uso.lower().replace(' ', '_')
    if clave in arquitecturas:
        return arquitecturas[clave]
    
    return f'Casos disponibles: {list(arquitecturas.keys())}'


@tool
def buscar_servicio_aws(categoria: str) -> str:
    """
    Lista servicios de AWS por categoría.
    
    Args:
        categoria: compute, storage, database, ai, o networking
    """
    catalogo = {
        'compute': ['EC2 (VMs)', 'Lambda (serverless)', 'ECS/EKS (contenedores)'],
        'storage': ['S3 (objetos)', 'EBS (bloques)', 'EFS (archivos)'],
        'database': ['RDS (SQL gestionado)', 'DynamoDB (NoSQL)', 'Aurora (serverless SQL)'],
        'ai': ['Bedrock (LLMs)', 'SageMaker (ML)', 'Rekognition (vision)'],
        'networking': ['VPC', 'CloudFront (CDN)', 'Route 53 (DNS)', 'ALB/NLB'],
    }
    
    cat = categoria.lower()
    if cat not in catalogo:
        return f'Categorías disponibles: {list(catalogo.keys())}'
    
    return '\n'.join(f'  - {s}' for s in catalogo[cat])