package com.fakenews.web_service.controller;

import com.fakenews.web_service.dto.AnalyzeRequest;
import com.fakenews.web_service.dto.AnalyzeResponse;
import com.fakenews.web_service.service.AnalyzeService;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/api")
@CrossOrigin(origins = "http://localhost:3000")
public class AnalyzeController {

    private static final Logger log =
            LoggerFactory.getLogger(AnalyzeController.class);

    private final AnalyzeService analyzeService;

    public AnalyzeController(AnalyzeService analyzeService) {
        this.analyzeService = analyzeService;
    }

    @PostMapping("/analyze")
    public AnalyzeResponse analyze(@RequestBody AnalyzeRequest request) {
        log.info("Analyze request received");
        return analyzeService.analyzeText(request.getText());
    }
}
