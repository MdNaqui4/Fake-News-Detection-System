package com.fakenews.web_service.service;

import org.springframework.stereotype.Service;
import org.springframework.web.client.RestTemplate;
import java.util.Map;

@Service
public class MlClientService {

    private final RestTemplate restTemplate = new RestTemplate();
    private static final String ML_API_URL = "http://localhost:8000/predict";

    public Map<String, Object> predict(String text) {
        Map<String, String> request = Map.of("text", text);
        return restTemplate.postForObject(ML_API_URL, request, Map.class);
    }
}
