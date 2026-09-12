import { cleanup, fireEvent, render, screen, waitFor } from "@testing-library/react";
import { afterAll, afterEach, beforeAll, describe, expect, it, vi } from "vitest";
import { SkillCatalog } from "./SkillCatalog";

vi.mock("../api", () => ({ resolveTaskboardUrl: (path: string) => path }));

const catalog = {
  backend: "desktop",
  scope: "project",
  availability: "available",
  updatedAt: "2026-09-12T00:00:00.000Z",
  skills: [{
    id: "skill-a",
    name: "Skill A",
    description: "A scoped description",
    path: "/skills/skill-a/SKILL.md",
    scope: "project",
    enabled: true,
    verification: "unknown",
  }],
};

describe("SkillCatalog", () => {
  const showModal = Object.getOwnPropertyDescriptor(HTMLDialogElement.prototype, "showModal");
  beforeAll(() => {
    // jsdom lacks the native dialog API; browser preview checks real modal behavior.
    Object.defineProperty(HTMLDialogElement.prototype, "showModal", {
      configurable: true,
      value() { this.setAttribute("open", ""); },
    });
  });
  afterAll(() => {
    if (showModal) Object.defineProperty(HTMLDialogElement.prototype, "showModal", showModal);
    else Reflect.deleteProperty(HTMLDialogElement.prototype, "showModal");
  });
  afterEach(() => {
    cleanup();
    vi.unstubAllGlobals();
  });

  it("defaults to the current project and exposes metadata without claiming execution", async () => {
    const fetchMock = vi.fn().mockResolvedValue({ ok: true, json: async () => catalog });
    vi.stubGlobal("fetch", fetchMock);
    render(<SkillCatalog projectId="ai-workbench" />);

    await screen.findByText("Skill A");
    expect(fetchMock).toHaveBeenCalledWith(
      "/api/projects/ai-workbench/skill-catalog?backend=desktop&scope=project",
      expect.objectContaining({ signal: expect.any(AbortSignal) }),
    );
    fireEvent.click(screen.getByRole("button", { name: "View Skill A details" }));
    expect(screen.getByRole("dialog", { name: "Skill A" })).toBeTruthy();
    expect(screen.getByText("The catalog shows discovered metadata only; no skill has been executed.")).toBeTruthy();
    expect(screen.getByText("End-to-end verification")).toBeTruthy();
  });

  it("keeps an unavailable worker distinct and shows its reported reason", async () => {
    const fetchMock = vi.fn()
      .mockResolvedValueOnce({ ok: true, json: async () => catalog })
      .mockResolvedValueOnce({ ok: true, json: async () => ({
        ...catalog,
        backend: "worker-20x",
        availability: "unavailable",
        reason: "Worker mapping is not configured.",
        skills: [],
      }) });
    vi.stubGlobal("fetch", fetchMock);
    render(<SkillCatalog projectId="ai-workbench" />);

    await screen.findByText("Skill A");
    fireEvent.click(screen.getByRole("button", { name: "20X Worker" }));
    await screen.findByText(/Worker mapping is not configured/);
    expect(screen.queryByText("Skill A")).toBeNull();
  });

  it("searches discovered skill metadata locally", async () => {
    vi.stubGlobal("fetch", vi.fn().mockResolvedValue({ ok: true, json: async () => catalog }));
    render(<SkillCatalog projectId="ai-workbench" />);

    await screen.findByText("Skill A");
    fireEvent.change(screen.getByRole("searchbox", { name: "Search skills" }), { target: { value: "absent" } });
    await waitFor(() => expect(screen.getByText("No matching skills.")).toBeTruthy());
  });

  it("refreshes only when requested", async () => {
    const fetchMock = vi.fn().mockResolvedValue({ ok: true, json: async () => catalog });
    vi.stubGlobal("fetch", fetchMock);
    render(<SkillCatalog projectId="ai-workbench" />);

    await screen.findByText("Skill A");
    expect(fetchMock).toHaveBeenCalledTimes(1);
    fireEvent.click(screen.getByRole("button", { name: "Refresh" }));
    await waitFor(() => expect(fetchMock).toHaveBeenCalledTimes(2));
  });
});
