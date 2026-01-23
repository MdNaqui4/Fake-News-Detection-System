package com.fakenews.web_service.service;

import com.fakenews.web_service.dto.AnalyzeResponse;
import org.springframework.stereotype.Service;

import java.util.Map;

@Service
public class AnalyzeService {

    private final MlClientService mlClientService;

    public AnalyzeService(MlClientService mlClientService) {
        this.mlClientService = mlClientService;
    }

    public AnalyzeResponse analyzeText(String text) {
        Map<String, Object> mlResponse = mlClientService.predict(text);

        return new AnalyzeResponse(
            mlResponse.get("label").toString(),
            Double.parseDouble(mlResponse.get("confidence").toString())
        );
    }
}
