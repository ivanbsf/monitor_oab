import logging
from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.cron import CronTrigger
from config import Config

logger = logging.getLogger(__name__)

def run_monitors(app):
    from monitor.tjmg import MonitorTJMG
    from monitor.trt3 import MonitorTRT3
    with app.app_context():
        logger.info("Iniciando execução automática dos monitores...")
        try:
            MonitorTJMG(app).executar()
        except Exception as e:
            logger.error(f"Erro no monitor TJMG: {e}")
        try:
            MonitorTRT3(app).executar()
        except Exception as e:
            logger.error(f"Erro no monitor TRT3: {e}")
        logger.info("Execução automática concluída.")

def init_scheduler(app):
    scheduler = BackgroundScheduler()
    scheduler.add_job(
        func=run_monitors,
        args=[app],
        trigger=CronTrigger(hour=Config.SCHEDULER_HOUR, minute=Config.SCHEDULER_MINUTE),
        id='monitor_diario',
        name='Monitor Diário DJE',
        replace_existing=True
    )
    scheduler.start()
    logger.info(f"Scheduler iniciado: execução diária às {Config.SCHEDULER_HOUR:02d}:{Config.SCHEDULER_MINUTE:02d}")
    return scheduler
