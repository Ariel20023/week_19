import json
import uuid

from confluent_kafka import Producer



class KafkaPublisher:
    def __init__(self,bootstrap_servers,topic,logger):
        self.topic = topic
        self.logger = logger
        self.producer = Producer({
            "bootstrap.servers": bootstrap_servers
        })

    

    def send(self, event: dict):
        # Kafka מקבל bytes בלבד
        value = json.dumps(event, ensure_ascii=False).encode("utf-8")

        self.logger.info("Sending event to Kafka")

        self.producer.produce(
            topic=self.topic,
            value=value
        )
        self.logger.info("Event sent successfully")