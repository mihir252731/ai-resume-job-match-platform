import { expect, test } from "@playwright/test";

test("dashboard renders core product messaging", async ({ page }) => {
  await page.goto("/");
  await expect(page.getByText("AI-Powered Talent Intelligence & Resume Screening Platform")).toBeVisible();
  await expect(page.getByText("Hybrid Scoring + Embedding Similarity")).toBeVisible();
  await expect(page.getByRole("link", { name: "Start New Analysis" })).toBeVisible();
});

test("navigation reaches the main workflow pages", async ({ page }) => {
  await page.goto("/");

  await page.getByRole("link", { name: "Upload Resume" }).click();
  await expect(page.getByRole("heading", { name: "Upload Resume" })).toBeVisible();
  await expect(page.getByRole("heading", { name: "Run Analysis" })).toBeVisible();

  await page.getByRole("link", { name: "Job Description" }).click();
  await expect(page.getByRole("heading", { name: "Paste Job Description" })).toBeVisible();

  await page.getByRole("link", { name: "Talent Intelligence", exact: true }).click();
  await expect(page.getByText("Talent Intelligence Layer")).toBeVisible();

  await page.getByRole("link", { name: "Previous Scans" }).click();
  await expect(page.getByRole("heading", { name: "Previous Scans" })).toBeVisible();
});
