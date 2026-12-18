import { Component, inject } from '@angular/core';
import { ActivatedRoute, Router } from '@angular/router';
import { Reserva } from '../model/reserva';
import { FormsModule } from '@angular/forms';
import { ServicioGrandesPremios } from '../servicio-grandes-premios';

@Component({
  imports: [FormsModule],
  selector: 'app-registro-reserva',
  styleUrl: './registro-reserva.css',
  templateUrl: './registro-reserva.html',
})
export class RegistroReserva {
  id_gran_premio: number = -1;
  reserva: Reserva = new Reserva();

  activatedRoute: ActivatedRoute = inject(ActivatedRoute);
  servicioGrandesPremios: ServicioGrandesPremios = inject(ServicioGrandesPremios);
  router: Router = inject(Router);

  ngOnInit() {
    const idParam =
      this.activatedRoute.snapshot.paramMap.get('id') ??
      this.activatedRoute.snapshot.paramMap.get('id_gran_premio') ??
      this.activatedRoute.snapshot.queryParamMap.get('id');

    this.id_gran_premio = Number(idParam);
  }

  registrarReserva() {
    if (!this.id_gran_premio || this.id_gran_premio <= 0) {
      alert('Error: no se ha podido identificar el Gran Premio.');
      return;
    }

    this.servicioGrandesPremios
      .registrarReserva(this.reserva, this.id_gran_premio)
      .subscribe({
        next: (res) => this.respuestaRegistroReserva(res),
        error: () => alert('Error al conectar con el servidor al registrar la reserva.'),
      });
  }

  respuestaRegistroReserva(res: string) {
    if (res !== 'ok') {
      alert(res);
    } else {
      this.router.navigate(['grandes-premios']);
    }
  }
}