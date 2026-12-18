import { TestBed } from '@angular/core/testing';
import { ServicioGrandesPremios } from './servicio-grandes-premios';

describe('ServicioGrandesPremios', () => {
  let service: ServicioGrandesPremios;

  beforeEach(() => {
    TestBed.configureTestingModule({});
    service = TestBed.inject(ServicioGrandesPremios);
  });

  it('should be created', () => {
    expect(service).toBeTruthy();
  });
});
