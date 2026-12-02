/*
 * Copyright (C) 2026 Consiglio Nazionale delle Ricerche
 *
 *     This program is free software: you can redistribute it and/or modify
 *     it under the terms of the GNU Affero General Public License as
 *     published by the Free Software Foundation, either version 3 of the
 *     License, or (at your option) any later version.
 *
 *     This program is distributed in the hope that it will be useful,
 *     but WITHOUT ANY WARRANTY; without even the implied warranty of
 *     MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
 *     GNU Affero General Public License for more details.
 *
 *     You should have received a copy of the GNU Affero General Public License
 *     along with this program.  If not, see <https://www.gnu.org/licenses/>.
 */
package it.cnr.iit.epas.timesheet.ugovpj;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertTrue;

import java.net.URI;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.file.Files;
import java.nio.file.Path;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.info.BuildProperties;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.core.env.Environment;

/**
 * Verifica la specifica OpenAPI esposta dal servizio e la salva in
 * target/openapi/openapi.json, da cui il workflow della documentazione genera la pagina di
 * riferimento delle API REST.
 */
@SpringBootTest(webEnvironment = SpringBootTest.WebEnvironment.RANDOM_PORT)
class OpenApiSpecTest {

  static final Path SPEC_FILE = Path.of("target", "openapi", "openapi.json");

  @Autowired
  private Environment environment;

  @Autowired
  private BuildProperties buildProperties;

  @Test
  void exportOpenApiSpec() throws Exception {
    String port = environment.getRequiredProperty("local.server.port");
    HttpResponse<String> response;
    try (HttpClient client = HttpClient.newHttpClient()) {
      response = client.send(
          HttpRequest.newBuilder(URI.create("http://localhost:" + port + "/v3/api-docs")).build(),
          HttpResponse.BodyHandlers.ofString());
    }

    assertEquals(200, response.statusCode(), "La specifica OpenAPI deve essere pubblica");
    String spec = response.body();
    assertTrue(spec.contains("\"/rest/v1/admin/syncAll\""), "Endpoint di amministrazione mancanti");
    assertTrue(spec.contains("\"version\":\"" + buildProperties.getVersion() + "\""),
        "La versione della specifica deve essere quella del servizio");

    Files.createDirectories(SPEC_FILE.getParent());
    Files.writeString(SPEC_FILE, spec);
  }
}
