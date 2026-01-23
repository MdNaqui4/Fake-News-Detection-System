package com.fakenews.web_service.dto;

public class AnalyzeResponse {
    private String label;
    private double confidence;

    public AnalyzeResponse(String label, double confidence) {
        this.label = label;
        this.confidence = confidence;
    }

    public String getLabel() { return label; }
    public double getConfidence() { return confidence; }
}
