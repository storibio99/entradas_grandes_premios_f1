import { Component, inject, signal } from '@angular/core';
import { Gran_premio } from '../model/gran_premio';
import { ActivatedRoute, Route, Router } from '@angular/router';
import { ServicioGrandesPremios } from '../servicio-grandes-premios';

@Component({
  imports: [],
  selector: 'app-detalles-gran-premio',
  styleUrl: './detalles-gran-premio.css',
  templateUrl: './detalles-gran-premio.html',
})
export class DetallesGranPremio {


  gran_premio = signal<Gran_premio>(new Gran_premio)
  id_gran_premio:number = -1


  activatedRoute:ActivatedRoute = inject(ActivatedRoute)
  servicioGrandesPremios:ServicioGrandesPremios = inject(ServicioGrandesPremios)
  router:Router = inject(Router)

  ngOnInit(){
    this.id_gran_premio = Number(this.activatedRoute.snapshot.paramMap.get("id"))
    this.servicioGrandesPremios.obtenerDetallesGranPremio(this.id_gran_premio)
    .subscribe( res => this.procesarRespuesta(res))
  }

  procesarRespuesta(res:Gran_premio){
    this.gran_premio.set(res)
    console.log("gran premio detalles:")
    console.log(res)
  }



  registrarReserva(id:number){
    this.router.navigate(["registro-reserva", id])
  }



  volver(){
    this.router.navigate(["grandes-premios"])
  }



}
