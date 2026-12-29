// The packaged runtime test imports the real Three module for scene/rig
// behavior. This adapter records the render submission on hosts with no WebGL.
export * from "three";

export class WebGLRenderer {
  domElement = { width: 0, height: 0 };
  shadowMap = {};
  setPixelRatio() {}
  setSize(width, height) {
    this.domElement.width = width;
    this.domElement.height = height;
  }
  getContext() {
    return { RENDERER: 0x1f01, getExtension: () => null, getParameter: () => "Node fixture, no WebGL" };
  }
  getDrawingBufferSize(result) { return result.set(this.domElement.width, this.domElement.height); }
  render(scene, camera) {
    scene.updateMatrixWorld(true);
    camera.updateMatrixWorld(true);
  }
  dispose() {}
}
