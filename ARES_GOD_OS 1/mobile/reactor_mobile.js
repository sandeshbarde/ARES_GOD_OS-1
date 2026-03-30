const scene = new THREE.Scene()

const camera = new THREE.PerspectiveCamera(
75,
1,
0.1,
1000
)

const renderer =
new THREE.WebGLRenderer({
alpha:true
})

renderer.setSize(200,200)

document
.getElementById("reactor")
.appendChild(renderer.domElement)


const geometry =
new THREE.TorusGeometry(
1,
0.3,
16,
100
)


const material =
new THREE.MeshBasicMaterial({

color:0x00ffff,
wireframe:true

})


const core =
new THREE.Mesh(
geometry,
material
)


scene.add(core)

camera.position.z = 3


function animate(){

requestAnimationFrame(animate)

core.rotation.x += 0.02
core.rotation.y += 0.02

renderer.render(scene,camera)

}

animate()