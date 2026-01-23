package com.fakenews.web_service.service;

import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.stereotype.Service;
import org.springframework.web.client.RestTemplate;

import java.util.Map;

@Service
public class MlClientService {

    private static final Logger log =
            LoggerFactory.getLogger(MlClientService.class);

    private static final String ML_API_URL =
            "http://localhost:8000/predict";

    private final RestTemplate restTemplate;

    public MlClientService(RestTemplate restTemplate) {
        this.restTemplate = restTemplate;
    }

    public Map<String, Object> predict(String text) {
        int attempts = 0;

        while (attempts < 3) {
            try {
                attempts++;
                log.info("Calling ML service (attempt {})", attempts);

                return restTemplate.postForObject(
                        ML_API_URL,
                        Map.of("text", text),
                        Map.class
                );

            } catch (Exception ex) {
                log.error("ML call failed (attempt {})", attempts, ex);

                if (attempts == 3) {
                    throw new RuntimeException(
                            "ML service unavailable after retries"
                    );
                }
            }
        }
        return null;
    }
}
